# Task Manager - Next.js Frontend

Beautiful Next.js 14 app connected to your FastAPI backend.

## 🚀 Quick Start (5 Minutes!)

### Step 1: Install Dependencies

```bash
npm install
```

### Step 2: Set Up Environment Variables

```bash
# Copy the example file
cp .env.local.example .env.local
```

Edit `.env.local`:

```env
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000

# Get a test token from your backend
DEV_TOKEN=your-token-here
```

**To get a test token:**

```bash
cd ../backend
python generate_test_token.py
# Copy the token and paste it in .env.local as DEV_TOKEN
```

### Step 3: Run the Development Server

```bash
npm run dev
```

Visit **http://localhost:3000/tasks** in your browser! 🎉

---

## 📁 Project Structure

```
nextjs-app/
├── lib/
│   └── api.ts              # TypeScript API client
├── actions/
│   └── tasks.ts            # Server Actions
├── components/
│   ├── TaskList.tsx        # Task list component
│   └── CreateTaskForm.tsx  # Create form component
├── app/
│   └── tasks/
│       └── page.tsx        # Main tasks page
└── .env.local              # Environment variables
```

---

## ✨ Features

### ✅ What's Included

- **Full CRUD Operations**
  - Create tasks with title, description, priority, tags
  - View all tasks in a beautiful list
  - Toggle completion status
  - Delete tasks

- **Modern UI**
  - Tailwind CSS styling
  - Responsive design
  - Loading states
  - Error handling
  - Success messages
  - Hover effects

- **Type Safety**
  - Full TypeScript support
  - API types from backend
  - Type-safe Server Actions

- **Best Practices**
  - Server Components for data fetching
  - Client Components for interactivity
  - Server Actions for mutations
  - Automatic revalidation

---

## 🎨 Customization

### Change Colors

Edit the Tailwind classes in the components:
- Primary color: `blue-600` → change to your color
- Hover states: `hover:bg-blue-700`
- Borders: `border-blue-300`

### Add More Features

**Filter by priority:**
```typescript
const [filter, setFilter] = useState<Priority | null>(null);
const filteredTasks = filter 
  ? tasks.filter(t => t.priority === filter) 
  : tasks;
```

**Search tasks:**
```typescript
const [search, setSearch] = useState("");
const searchedTasks = filterTasks(tasks, { search });
```

**Sort tasks:**
```typescript
const [sortBy, setSortBy] = useState<"created" | "priority">("created");
const sortedTasks = sortTasks(tasks, sortBy);
```

---

## 🔐 Authentication

### Current Setup (Development)

Uses a test token from environment variables.

### Production Setup (BetterAuth)

Replace `getAPI()` in `actions/tasks.ts`:

```typescript
import { auth } from "@/lib/auth";

async function getAPI(): Promise<TaskAPI> {
  const session = await auth.api.getSession();
  if (!session) {
    throw new Error("Not authenticated");
  }
  return new TaskAPI(session.token);
}
```

---

## 🐛 Troubleshooting

### "Cannot connect to API"

**Check:**
1. Backend is running: `cd backend && uvicorn app.main:app --reload`
2. Backend URL is correct: `NEXT_PUBLIC_API_URL=http://localhost:8000`
3. CORS is configured in backend for `http://localhost:3000`

### "Not authenticated" error

**Check:**
1. `DEV_TOKEN` is set in `.env.local`
2. Token is valid (generate new one if needed)
3. Backend `AUTH_SECRET` matches

### "Module not found" errors

**Fix:**
```bash
rm -rf node_modules package-lock.json
npm install
```

### Type errors

**Check:**
1. TypeScript version: `npm install typescript@latest`
2. Types match backend: Review `lib/api.ts` types

---

## 📚 API Client Usage

### In Server Components

```typescript
import { getTasks } from "@/actions/tasks";

export default async function Page() {
  const tasks = await getTasks();
  return <TaskList tasks={tasks} />;
}
```

### In Client Components

```typescript
"use client";
import { createTask } from "@/actions/tasks";

const result = await createTask({
  title: "New task",
  priority: "high"
});

if (result.success) {
  console.log("Created:", result.data);
}
```

### Direct API Usage

```typescript
import { TaskAPI } from "@/lib/api";

const api = new TaskAPI(token);
const tasks = await api.getTasks();
```

---

## 🚀 Deployment

### Deploy to Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

**Environment Variables in Vercel:**
1. Go to Project Settings → Environment Variables
2. Add `NEXT_PUBLIC_API_URL` (your backend URL)
3. Add `AUTH_SECRET` (matches backend)

### Update Backend CORS

Add your Vercel URL to backend `.env`:

```env
CORS_ORIGINS=https://your-app.vercel.app,http://localhost:3000
```

---

## 📖 Learn More

- [Next.js Documentation](https://nextjs.org/docs)
- [Server Actions](https://nextjs.org/docs/app/building-your-application/data-fetching/server-actions-and-mutations)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [Backend API Docs](http://localhost:8000/api/v1/docs)

---

## 🎯 What's Next?

### Easy Wins
- [ ] Add due date picker
- [ ] Add task editing (inline or modal)
- [ ] Add task categories/projects
- [ ] Add dark mode
- [ ] Add keyboard shortcuts

### Advanced
- [ ] Real-time updates with WebSockets
- [ ] Drag-and-drop task reordering
- [ ] Task attachments
- [ ] Notifications
- [ ] Analytics dashboard

---

**Your Next.js app is ready! Start building!** 🚀
