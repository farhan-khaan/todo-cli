# 🚀 Complete Setup Guide - Next.js + Backend Integration

## ✅ Step-by-Step Setup

### Prerequisites

- ✅ Backend API running at http://localhost:8000
- ✅ Node.js 18+ installed
- ✅ npm or yarn package manager

---

## 📦 Installation

### Step 1: Install Dependencies

```bash
cd nextjs-app
npm install
```

This installs:
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS (you'll need to add this)

### Step 2: Add Tailwind CSS

```bash
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

---

## 🔧 Configuration

### Step 3: Environment Variables

```bash
cp .env.local.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
DEV_TOKEN=paste-your-token-here
```

### Step 4: Get Your Test Token

In a new terminal:

```bash
cd ../backend
python generate_test_token.py
```

Copy the token and paste it as `DEV_TOKEN` in `.env.local`

---

## 🎯 Running the App

### Step 5: Start Development Server

```bash
npm run dev
```

### Step 6: Open in Browser

Visit: **http://localhost:3000/tasks**

You should see:
- Stats showing 0 tasks
- Create task form on the left
- Empty task list on the right

---

## ✨ Test It Out!

### Create Your First Task

1. Fill in the title: "Test my new app!"
2. Add description: "This is working perfectly"
3. Select priority: "High"
4. Add tags: "test, demo"
5. Click "Create Task"

✅ You should see:
- Success message
- Task appears in the list
- Stats update automatically

### Interact with Tasks

- **Toggle completion**: Click the checkbox
- **Delete task**: Hover and click delete button
- **Auto-refresh**: Changes reflect immediately

---

## 🐛 Common Issues & Fixes

### Issue: "Cannot connect to API"

**Solution:**
```bash
# Check backend is running
cd backend
uvicorn app.main:app --reload

# Check URL in .env.local
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Issue: "Not authenticated"

**Solution:**
```bash
# Generate fresh token
cd backend
python generate_test_token.py

# Copy token to .env.local
# DEV_TOKEN=<paste-here>

# Restart Next.js dev server
```

### Issue: Module not found errors

**Solution:**
```bash
# Clean install
rm -rf node_modules package-lock.json
npm install

# Restart dev server
npm run dev
```

### Issue: Tailwind styles not working

**Solution:**
```bash
# Install Tailwind
npm install -D tailwindcss postcss autoprefixer

# Initialize
npx tailwindcss init -p

# Make sure tailwind.config.js has correct content paths
```

---

## 📁 File Structure Explained

```
nextjs-app/
│
├── lib/
│   └── api.ts              # ⭐ API client with TypeScript types
│                           # All API calls go through here
│
├── actions/
│   └── tasks.ts            # ⭐ Server Actions for mutations
│                           # Used by components to modify data
│
├── components/
│   ├── TaskList.tsx        # 📋 Displays all tasks
│   └── CreateTaskForm.tsx  # ➕ Form to create tasks
│
├── app/
│   ├── layout.tsx          # Root layout
│   ├── globals.css         # Global styles
│   └── tasks/
│       └── page.tsx        # ⭐ Main tasks page (Server Component)
│
├── .env.local              # 🔐 Environment variables (DO NOT COMMIT)
├── package.json            # Dependencies
├── tsconfig.json           # TypeScript config
├── tailwind.config.js      # Tailwind config
└── next.config.js          # Next.js config
```

---

## 🎨 Customization Guide

### Change Theme Colors

Edit components to change from blue to your color:

```tsx
// In components, change:
bg-blue-600     → bg-purple-600
text-blue-600   → text-purple-600
border-blue-300 → border-purple-300
```

### Add More Features

**1. Filter by Status**

In `app/tasks/page.tsx`:

```tsx
const completedTasks = tasks.filter(t => t.completed);
const pendingTasks = tasks.filter(t => !t.completed);
```

**2. Search Tasks**

```tsx
"use client";
import { filterTasks } from "@/lib/api";

const [search, setSearch] = useState("");
const filtered = filterTasks(tasks, { search });
```

**3. Sort Tasks**

```tsx
import { sortTasks } from "@/lib/api";

const sorted = sortTasks(tasks, "priority"); // or "created", "title"
```

---

## 🚀 Next Steps

### For Your Hackathon

1. **✅ It's Working!**
   - Create, view, toggle, delete tasks
   - All features functional

2. **🎨 Customize It**
   - Change colors to match your brand
   - Add your logo
   - Tweak the UI

3. **➕ Add Features**
   - Task editing
   - Due dates
   - Categories
   - Dark mode

4. **🌐 Deploy It**
   - Deploy backend to Render/Railway
   - Deploy frontend to Vercel
   - Update environment variables

---

## 🔐 Production Authentication

When ready for production, replace the test token with BetterAuth:

### Install BetterAuth

```bash
npm install better-auth
```

### Update actions/tasks.ts

```typescript
import { auth } from "@/lib/auth";

async function getAPI(): Promise<TaskAPI> {
  const session = await auth.api.getSession();
  if (!session) {
    redirect("/login");
  }
  return new TaskAPI(session.token);
}
```

---

## 📚 Learn More

- **Backend API**: http://localhost:8000/api/v1/docs
- **Next.js Docs**: https://nextjs.org/docs
- **Server Actions**: https://nextjs.org/docs/app/building-your-application/data-fetching/server-actions-and-mutations
- **Tailwind**: https://tailwindcss.com/docs

---

## 🎉 Congratulations!

Your full-stack task management app is ready!

**What you have:**
- ✅ Backend API (FastAPI)
- ✅ Frontend UI (Next.js)
- ✅ Full CRUD operations
- ✅ Type-safe code
- ✅ Modern UI with Tailwind
- ✅ Server Actions
- ✅ Authentication ready

**You're ready for your hackathon!** 🏆

---

**Questions?** Check:
- `README.md` for quick reference
- `NEXTJS_INTEGRATION.md` for detailed integration guide
- Backend docs at http://localhost:8000/api/v1/docs
