import { apiFetch } from "@/lib/api-client"

export async function getAllModules() {
  const res = await apiFetch("/admin/modules")
  if (!res.ok) throw new Error("Failed to fetch modules")
  return res.json()
}

export async function createModule(name: string) {
  const res = await apiFetch("/admin/modules", {
    method: "POST",
    body: JSON.stringify({ ModuleName: name }),
  })
  if (!res.ok) throw new Error("Failed to create module")
}

export async function updateModule(id: number, name: string) {
  const res = await apiFetch(`/admin/modules/${id}`, {
    method: "PUT",
    body: JSON.stringify({ ModuleName: name }),
  })
  if (!res.ok) throw new Error("Failed to update module")
}

export async function deleteModule(id: number) {
  const res = await apiFetch(`/admin/modules/${id}`, {
    method: "DELETE",
  })
  if (!res.ok) throw new Error("Failed to delete module")
}
