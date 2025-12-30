/**
 * Tasks Page - Main page for task management
 * Server Component that fetches and displays tasks
 */

import { getTasks } from "@/actions/tasks";
import TaskList from "@/components/TaskList";
import CreateTaskForm from "@/components/CreateTaskForm";
import Link from "next/link";
import { Task } from "@/lib/api";

export const dynamic = "force-dynamic";

export default async function TasksPage() {
  let tasks: Task[] = [];
  let error = null;

  try {
    tasks = await getTasks();
  } catch (e) {
    error = e instanceof Error ? e.message : "Failed to load tasks";
    console.error("Error loading tasks:", e);
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <header className="bg-white border-b shadow-sm">
        <div className="container mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900 flex items-center gap-3">
                <span className="text-4xl">✅</span>
                Task Manager
              </h1>
              <p className="text-gray-600 mt-1">
                Manage your tasks efficiently
              </p>
            </div>
            <Link
              href="/"
              className="px-4 py-2 text-blue-600 hover:bg-blue-50 rounded-lg
                       font-medium transition-colors"
            >
              ← Home
            </Link>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="container mx-auto px-4 py-8">
        {/* Error Display */}
        {error && (
          <div className="mb-8 p-6 bg-red-50 border-2 border-red-200 rounded-lg">
            <h3 className="text-lg font-semibold text-red-800 mb-2">
              ⚠️ Error Loading Tasks
            </h3>
            <p className="text-red-700">{error}</p>
            <div className="text-sm text-red-600 mt-2">
              Make sure:
              <ul className="list-disc list-inside mt-1 space-y-1">
                <li>Backend API is running (http://localhost:8000)</li>
                <li>DEV_TOKEN is set in .env.local</li>
                <li>NEXT_PUBLIC_API_URL is correct</li>
              </ul>
            </div>
          </div>
        )}

        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
          <div className="bg-white rounded-lg border-2 p-6 shadow-sm">
            <div className="text-sm font-medium text-gray-600">Total Tasks</div>
            <div className="text-3xl font-bold text-gray-900 mt-1">
              {tasks.length}
            </div>
          </div>
          <div className="bg-white rounded-lg border-2 p-6 shadow-sm">
            <div className="text-sm font-medium text-gray-600">Completed</div>
            <div className="text-3xl font-bold text-green-600 mt-1">
              {tasks.filter((t) => t.completed).length}
            </div>
          </div>
          <div className="bg-white rounded-lg border-2 p-6 shadow-sm">
            <div className="text-sm font-medium text-gray-600">Pending</div>
            <div className="text-3xl font-bold text-blue-600 mt-1">
              {tasks.filter((t) => !t.completed).length}
            </div>
          </div>
        </div>

        {/* Main Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Create Form */}
          <div className="lg:col-span-1">
            <CreateTaskForm />
          </div>

          {/* Task List */}
          <div className="lg:col-span-2">
            <div className="mb-4">
              <h2 className="text-2xl font-bold text-gray-900">
                Your Tasks
              </h2>
              <p className="text-gray-600 mt-1">
                {tasks.length === 0
                  ? "No tasks yet. Create one to get started!"
                  : `Showing ${tasks.length} task${tasks.length !== 1 ? "s" : ""}`}
              </p>
            </div>
            <TaskList tasks={tasks} />
          </div>
        </div>
      </main>
    </div>
  );
}
