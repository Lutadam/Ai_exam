# grader/modules/database/metrics.py
from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import math

embed_model = SentenceTransformer("all-MiniLM-L6-v2")
ppl_tokenizer = AutoTokenizer.from_pretrained("gpt2")
ppl_model = AutoModelForCausalLM.from_pretrained("gpt2")

def semantic_similarity(text1, text2):
    emb1 = embed_model.encode(text1, convert_to_tensor=True)
    emb2 = embed_model.encode(text2, convert_to_tensor=True)
    return float(util.cos_sim(emb1, emb2))

def relevance(question, answer):
    return semantic_similarity(question, answer)

def perplexity(text):
    encodings = ppl_tokenizer(text, return_tensors='pt')
    max_length = ppl_model.config.n_positions
    stride = 512
    nlls = []
    for i in range(0, encodings.input_ids.size(1), stride):
        begin_loc = max(i + stride - max_length, 0)
        end_loc = min(i + stride, encodings.input_ids.size(1))
        trg_len = end_loc - i
        input_ids = encodings.input_ids[:, begin_loc:end_loc]
        target_ids = input_ids.clone()
        target_ids[:, :-trg_len] = -100
        with torch.no_grad():
            outputs = ppl_model(input_ids, labels=target_ids)
            neg_log_likelihood = outputs.loss * trg_len
        nlls.append(neg_log_likelihood)
    ppl = torch.exp(torch.stack(nlls).sum() / end_loc)
    return float(ppl)

def coherence(text):
    # Simple heuristic: lower perplexity = higher coherence
    ppl = perplexity(text)
    scaled = 10 - math.log1p(ppl) 
    return max(0, scaled)  
