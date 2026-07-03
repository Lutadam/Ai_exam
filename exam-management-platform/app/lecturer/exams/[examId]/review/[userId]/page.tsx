'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import {
  fetchStudentExamForReview,
  updateStudentQuestionReview,
  StudentExamQuestion,
} from '@/services/lecturer/lecturerService';
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { AlertCircle, CheckCircle } from 'lucide-react';
import Link from 'next/link';
import { apiFetch } from '@/lib/api-client';

export default function ReviewStudentPage() {
  const { examId, userId } = useParams();
  const router = useRouter();

  const [studentName, setStudentName] = useState('');
  const [examTitle, setExamTitle] = useState('');
  const [moduleName, setModuleName] = useState('');
  const [questions, setQuestions] = useState<StudentExamQuestion[]>([]);
  const [loading, setLoading] = useState(true);
  const [savingIds, setSavingIds] = useState<number[]>([]);

  useEffect(() => {
    if (!examId || !userId) return;

    const loadExam = async () => {
      try {
        const data = await fetchStudentExamForReview(
          Number(examId),
          Number(userId)
        );
        setStudentName(data.StudentName);
        setExamTitle(data.Title);
        setModuleName(data.ModuleName);
        setQuestions(data.Questions);
      } catch (err) {
        console.error(err);
        alert('Failed to load student exam for review');
      } finally {
        setLoading(false);
      }
    };

    loadExam();
  }, [examId, userId]);

  const handleSave = async (question: StudentExamQuestion) => {
    if (!examId || !userId) return;
    try {
      setSavingIds(prev => [...prev, question.StdAnswerId]);
      await updateStudentQuestionReview(
        Number(examId),
        Number(userId),
        question.StdAnswerId,
        question.SecondScore || 0,
        question.SecondFeedback || ''
      );
      // Mark NeedReview = 0 locally
      setQuestions(prev =>
        prev.map(q =>
          q.StdAnswerId === question.StdAnswerId ? { ...q, NeedReview: 0 } : q
        )
      );
      alert('Saved successfully');
    } catch (err: any) {
      console.error(err);
      alert('Failed to save review');
    } finally {
      setSavingIds(prev => prev.filter(id => id !== question.StdAnswerId));
    }
  };

  const toggleReview = (question: StudentExamQuestion) => {
    setQuestions(prev =>
      prev.map(q =>
        q.StdAnswerId === question.StdAnswerId
          ? { ...q, NeedReview: q.NeedReview === 1 ? 0 : 1 }
          : q
      )
    );
  };

  if (loading) return <p className="p-4">Loading...</p>;

  return (
    <div className="min-h-screen bg-gray-50 p-4">
      <div className="flex items-center gap-4 mb-6">
        <Link href={`/lecturer/exams/${examId}/results`}>
          <Button variant="ghost" size="sm">
            Back to Results
          </Button>
        </Link>
        <h1 className="text-xl font-bold">
          {examTitle} - {studentName}
        </h1>
      </div>

      <p className="mb-4 text-gray-600">Module: {moduleName}</p>

      {questions.map((q, idx) => (
        <Card key={q.StdAnswerId} className="mb-4">
          <CardHeader className="flex justify-between items-start flex-row">
            <div className="flex items-center gap-2">
              <CardTitle className="text-lg">Question {idx + 1}</CardTitle>
              {q.NeedReview === 1 ? (
                <AlertCircle className="w-5 h-5 text-red-500" />
              ) : (
                <CheckCircle className="w-5 h-5 text-green-500" />
              )}
              <input
                type="checkbox"
                checked={q.NeedReview === 0}
                onChange={() => toggleReview(q)}
              />
            </div>
            <div >
              <span className="text-sm text-gray-500">
                Total Marks: {q.TotalMark}
              </span>
            </div>
          </CardHeader>
          <CardContent>
            <p className="mb-2 font-semibold">{q.QuestionText}</p>
            <p className="mb-2 text-gray-700">Student Answer: {q.StdAnswer}</p>

            <div className="grid grid-cols-2 gap-4 mb-4">
              {/* First Feedback/Score - read-only */}
              <div>
                <label className="block mb-1 text-sm font-medium">
                  Feedback (Original) Read-only
                </label>
                <Textarea
                  value={q.Feedback ?? ''}
                  readOnly
                  className="bg-gray-100 "
                />
              </div>
              <div>
                <label className="block mb-1 text-sm font-medium">
                  Score (Original) Read-only
                </label>
                <Input
                  type="number"
                  value={q.Score ?? 0}
                  readOnly
                  className="bg-gray-100"
                />
              </div>

              {/* Second Feedback/Score - editable */}
              <div>
                <label className="block mb-1 text-sm font-medium">
                  Feedback (Your Review)
                </label>
                <Textarea
                  value={q.SecondFeedback ?? ''}
                  onChange={e =>
                    setQuestions(prev =>
                      prev.map(quest =>
                        quest.StdAnswerId === q.StdAnswerId
                          ? { ...quest, SecondFeedback: e.target.value }
                          : quest
                      )
                    )
                  }
                />
              </div>
              <div>
                <label className="block mb-1 text-sm font-medium">
                  Score (Your Review)
                </label>
                <Input
                  type="number"
                  min={0}
                  max={q.TotalMark}
                  value={q.SecondScore ?? 0}
                  onChange={e =>
                    setQuestions(prev =>
                      prev.map(quest =>
                        quest.StdAnswerId === q.StdAnswerId
                          ? { ...quest, SecondScore: Number(e.target.value) }
                          : quest
                      )
                    )
                  }
                />
              </div>
            </div>

            
          </CardContent>
        </Card>
      ))}

      <Button
        className="mt-4 bg-black text-white hover:bg-gray-800"
        onClick={async () => {
          await apiFetch(
            `/lecturer/exams/${examId}/review/${userId}/finalize`,
            { method: 'PUT' }
          );
          alert('Exam review finalized!');
          window.location.reload();
        }}
      >
        Finalize Review & Complete Exam
      </Button>
    </div>
  );
}
