# Next.js Integration Guide - Task CRUD API

Complete guide for integrating your FastAPI backend with Next.js + BetterAuth.

## 🎯 Overview

Your backend API is ready to integrate with:
- **Next.js 14+** (App Router)
- **BetterAuth** for authentication
- **TypeScript** for type safety
- **Server Actions** or **Client Components**

## 📋 Prerequisites

```bash
# Your backend should be running
cd backend
uvicorn app.main:app --reload
# Backend at: http://localhost:8000
```

## 🚀 Quick Setup

### 1. Install Dependencies

```bash
cd your-nextjs-app
npm install better-auth
```

### 2. Configure Environment Variables

Create `.env.local`:

```env
# Backend API
NEXT_PUBLIC_API_URL=http://localhost:8000

# BetterAuth (shared with backend)
AUTH_SECRET=your-super-secret-key-change-this
AUTH_URL=http://localhost:3000
```

**Important**: `AUTH_SECRET` must match your backend's `AUTH_SECRET` in `backend/.env`

---

## 🔐 BetterAuth Setup

### Configure BetterAuth

Create `lib/auth.ts`:

```typescript
import { BetterAuth } from "better-auth";

export const auth = BetterAuth({
  secret: process.env.AUTH_SECRET!,
  database: {
    // Your database config
  },
  jwt: {
    algorithm: "HS256",
    expiresIn: "30m", // Match backend AUTH_TOKEN_EXPIRE_MINUTES
  },
  // Other BetterAuth config
});

export type Session = typeof auth.$Infer.Session;
```

### Get User Session

```typescript
import { auth } from "@/lib/auth";

export async function getSession() {
  const session = await auth.api.getSession();
  return session;
}
```

---

## 📡 API Client

### Create API Client (`lib/api.ts`)

```typescript
const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export class TaskAPI {
  private baseURL: string;
  private token: string | null;

  constructor(token?: string) {
    this.baseURL = `${API_URL}/api/v1`;
    this.token = token || null;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const headers: HeadersInit = {
      "Content-Type": "application/json",
      ...options.headers,
    };

    if (this.token) {
      headers["Authorization"] = `Bearer ${this.token}`;
    }

    const response = await fetch(`${this.baseURL}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({
        detail: "Unknown error",
      }));
      throw new Error(error.detail || `HTTP ${response.status}`);
    }

    // Handle 204 No Content
    if (response.status === 204) {
      return undefined as T;
    }

    return response.json();
  }

  // CREATE
  async createTask(data: TaskCreate): Promise<Task> {
    return this.request<Task>("/tasks", {
      method: "POST",
      body: JSON.stringify(data),
    });
  }

  // READ ALL
  async getTasks(): Promise<Task[]> {
    return this.request<Task[]>("/tasks");
  }

  // READ ONE
  async getTask(id: string): Promise<Task> {
    return this.request<Task>(`/tasks/${id}`);
  }

  // UPDATE
  async updateTask(id: string, data: TaskUpdate): Promise<Task> {
    return this.request<Task>(`/tasks/${id}`, {
      method: "PATCH",
      body: JSON.stringify(data),
    });
  }

  // DELETE
  async deleteTask(id: string): Promise<void> {
    return this.request<void>(`/tasks/${id}`, {
      method: "DELETE",
    });
  }
}

// Type definitions
export interface Task {
  id: string;
  user_id: string;
  title: string;
  description: string | null;
  completed: boolean;
  priority: "low" | "medium" | "high";
  due_date: string | null;
  tags: string[];
  created_at: string;
  updated_at: string;
  completed_at: string | null;
}

export interface TaskCreate {
  title: string;
  description?: string;
  priority?: "low" | "medium" | "high";
  due_date?: string;
  tags?: string[];
}

export interface TaskUpdate {
  title?: string;
  description?: string;
  completed?: boolean;
  priority?: "low" | "medium" | "high";
  due_date?: string;
  tags?: string[];
}
```

---

## 🎨 Usage Examples

### Server Actions (Recommended)

Create `actions/tasks.ts`:

```typescript
"use server";

import { auth } from "@/lib/auth";
import { TaskAPI, TaskCreate, TaskUpdate } from "@/lib/api";
import { revalidatePath } from "next/cache";

async function getAPI() {
  const session = await auth.api.getSession();
  if (!session) {
    throw new Error("Not authenticated");
  }
  return new TaskAPI(session.token);
}

export async function createTask(data: TaskCreate) {
  const api = await getAPI();
  const task = await api.createTask(data);
  revalidatePath("/tasks");
  return task;
}

export async function getTasks() {
  const api = await getAPI();
  return api.getTasks();
}

export async function updateTask(id: string, data: TaskUpdate) {
  const api = await getAPI();
  const task = await api.updateTask(id, data);
  revalidatePath("/tasks");
  return task;
}

export async function deleteTask(id: string) {
  const api = await getAPI();
  await api.deleteTask(id);
  revalidatePath("/tasks");
}

export async function toggleTaskComplete(id: string, completed: boolean) {
  return updateTask(id, { completed });
}
```

### Server Component

```typescript
// app/tasks/page.tsx
import { getTasks } from "@/actions/tasks";
import TaskList from "@/components/TaskList";

export default async function TasksPage() {
  const tasks = await getTasks();

  return (
    <div>
      <h1>My Tasks</h1>
      <TaskList tasks={tasks} />
    </div>
  );
}
```

### Client Component

```typescript
"use client";

import { Task } from "@/lib/api";
import { updateTask, deleteTask } from "@/actions/tasks";
import { useState } from "react";

export default function TaskList({ tasks }: { tasks: Task[] }) {
  const [loading, setLoading] = useState<string | null>(null);

  const handleToggle = async (task: Task) => {
    setLoading(task.id);
    try {
      await updateTask(task.id, { completed: !task.completed });
    } catch (error) {
      console.error("Failed to update task:", error);
    } finally {
      setLoading(null);
    }
  };

  const handleDelete = async (taskId: string) => {
    if (!confirm("Delete this task?")) return;

    setLoading(taskId);
    try {
      await deleteTask(taskId);
    } catch (error) {
      console.error("Failed to delete task:", error);
    } finally {
      setLoading(null);
    }
  };

  return (
    <ul className="space-y-2">
      {tasks.map((task) => (
        <li key={task.id} className="flex items-center gap-4 p-4 border rounded">
          <input
            type="checkbox"
            checked={task.completed}
            onChange={() => handleToggle(task)}
            disabled={loading === task.id}
            className="w-5 h-5"
          />
          <div className="flex-1">
            <h3 className={task.completed ? "line-through" : ""}>
              {task.title}
            </h3>
            {task.description && (
              <p className="text-sm text-gray-600">{task.description}</p>
            )}
            <div className="flex gap-2 mt-2">
              <span className="text-xs px-2 py-1 bg-gray-100 rounded">
                {task.priority}
              </span>
              {task.tags.map((tag) => (
                <span key={tag} className="text-xs px-2 py-1 bg-blue-100 rounded">
                  {tag}
                </span>
              ))}
            </div>
          </div>
          <button
            onClick={() => handleDelete(task.id)}
            disabled={loading === task.id}
            className="px-3 py-1 text-red-600 hover:bg-red-50 rounded"
          >
            Delete
          </button>
        </li>
      ))}
    </ul>
  );
}
```

### Create Task Form

```typescript
"use client";

import { createTask } from "@/actions/tasks";
import { useState } from "react";
import { useRouter } from "next/navigation";

export default function CreateTaskForm() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] = useState<"low" | "medium" | "high">("medium");
  const [loading, setLoading] = useState(false);
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      await createTask({
        title,
        description: description || undefined,
        priority,
      });

      // Reset form
      setTitle("");
      setDescription("");
      setPriority("medium");

      router.refresh();
    } catch (error) {
      console.error("Failed to create task:", error);
      alert("Failed to create task");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-sm font-medium mb-1">
          Title *
        </label>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
          maxLength={500}
          className="w-full px-3 py-2 border rounded"
          placeholder="What needs to be done?"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">
          Description
        </label>
        <textarea
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          maxLength={5000}
          rows={3}
          className="w-full px-3 py-2 border rounded"
          placeholder="Add details..."
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">
          Priority
        </label>
        <select
          value={priority}
          onChange={(e) => setPriority(e.target.value as any)}
          className="px-3 py-2 border rounded"
        >
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>

      <button
        type="submit"
        disabled={loading || !title}
        className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:opacity-50"
      >
        {loading ? "Creating..." : "Create Task"}
      </button>
    </form>
  );
}
```

---

## 🔒 Authentication Flow

### 1. User logs in via BetterAuth
```typescript
// BetterAuth handles login and generates JWT
const session = await auth.api.signIn({
  email: "user@example.com",
  password: "password"
});
// session.token contains the JWT
```

### 2. Pass token to API
```typescript
const api = new TaskAPI(session.token);
const tasks = await api.getTasks();
```

### 3. Backend validates token
- Verifies JWT signature
- Extracts user_id from `sub` claim
- Filters tasks by user_id

---

## 🛡️ Error Handling

```typescript
try {
  await api.createTask({ title: "New task" });
} catch (error) {
  if (error instanceof Error) {
    // Handle specific errors
    if (error.message.includes("401")) {
      // Redirect to login
      router.push("/login");
    } else if (error.message.includes("422")) {
      // Validation error
      alert("Invalid input");
    } else {
      // Generic error
      console.error(error);
    }
  }
}
```

---

## 🧪 Testing Integration

### Test with curl

```bash
# Get your JWT token from BetterAuth
TOKEN="your-jwt-token-here"

# Create task
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test from Next.js"}'
```

---

## 📚 API Reference

See `backend/API_DOCUMENTATION.md` for complete API documentation.

---

## 🎯 Best Practices

1. **Use Server Actions** for data mutations (create, update, delete)
2. **Revalidate paths** after mutations with `revalidatePath()`
3. **Handle loading states** in client components
4. **Show optimistic UI** for better UX
5. **Implement error boundaries** for graceful error handling
6. **Use TypeScript** for type safety
7. **Cache API responses** when appropriate

---

## 🚀 Deployment

### Backend
- Deploy to Render, Railway, or Fly.io
- Set environment variables
- Run migrations: `alembic upgrade head`

### Frontend
- Deploy to Vercel
- Set `NEXT_PUBLIC_API_URL` to your backend URL
- Ensure `AUTH_SECRET` matches backend

---

## 💡 Tips

- **CORS**: Already configured in backend for `localhost:3000`
- **Add your production domain** to `CORS_ORIGINS` in backend `.env`
- **Token refresh**: Implement in BetterAuth for seamless UX
- **Loading states**: Use React Suspense for better UX
- **Error messages**: Display user-friendly error messages

---

## 📞 Troubleshooting

**401 Unauthorized**
- Check token is valid
- Verify AUTH_SECRET matches between frontend and backend
- Check token hasn't expired

**403 Forbidden**
- Check Authorization header format: `Bearer {token}`
- Ensure user is logged in

**CORS errors**
- Add your frontend domain to backend `CORS_ORIGINS`
- Check backend is running

**422 Validation errors**
- Check request body matches API schema
- Verify required fields are present
- Check field length limits

---

**Your API is ready for Next.js integration!** 🎉

Start building your frontend and connect to these endpoints. All authentication and authorization is handled automatically!
