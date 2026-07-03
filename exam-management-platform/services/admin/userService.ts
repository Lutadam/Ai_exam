import { apiFetch } from "@/lib/api-client";

export type User = {
  UserId: number;
  Username: string;
  UserRoleId: number;
  UserRole: string;
};

export type Role = {
  UserRoleId: number;
  UserRole: string;
};

export async function fetchUsers(): Promise<User[]> {
  const res = await apiFetch("/admin/users");
  if (!res.ok) throw new Error("Failed to fetch users");
  return res.json();
}

export async function fetchRoles(): Promise<Role[]> {
  const res = await apiFetch("/admin/roles");
  if (!res.ok) throw new Error("Failed to fetch roles");
  return res.json();
}

export async function updateUser(user: {
  UserId: number;
  Username: string;
  Password?: string;
  UserRoleId: number;
}) {
  const res = await apiFetch(`/admin/users/${user.UserId}`, {
    method: "PUT",
    body: JSON.stringify(user),
  });
  if (!res.ok) {
    const error = await res.json();
    throw new Error(error.detail || "Failed to update user");
  }
  return res.json();
}

export async function createUser(user: { Username: string; Password: string; UserRoleId: number }) {
  const res = await apiFetch("/admin/users", {
    method: "POST",
    body: JSON.stringify(user),
  });
  if (!res.ok) throw new Error("Failed to create user");
  return res.json();
}

export async function deleteUser(userId: number) {
  const response = await apiFetch(`/admin/users/${userId}/delete`, {
    method: "POST",
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || "Failed to delete user");
  }
}
