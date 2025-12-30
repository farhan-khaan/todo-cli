/**
 * Task List Component
 * 
 * Usage:
 *   <TaskList tasks={tasks} />
 */

"use client";

import { Task, formatTimeAgo, getPriorityColor } from "@/lib/api";
import { updateTask, deleteTask } from "@/actions/tasks";
import { useState, useTransition } from "react";
import { useRouter } from "next/navigation";

interface TaskListProps {
  tasks: Task[];
}

export default function TaskList({ tasks }: TaskListProps) {
  const [loadingId, setLoadingId] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();
  const router = useRouter();

  const handleToggle = async (task: Task) => {
    setLoadingId(task.id);
    startTransition(async () => {
      const result = await updateTask(task.id, {
        completed: !task.completed,
      });
      if (!result.success) {
        alert(result.error);
      }
      setLoadingId(null);
    });
  };

  const handleDelete = async (taskId: string) => {
    if (!confirm("Are you sure you want to delete this task?")) return;

    setLoadingId(taskId);
    startTransition(async () => {
      const result = await deleteTask(taskId);
      if (!result.success) {
        alert(result.error);
      }
      setLoadingId(null);
    });
  };

  if (tasks.length === 0) {
    return (
      <div className="text-center py-12 text-gray-500">
        <p className="text-lg">No tasks yet</p>
        <p className="text-sm mt-2">Create your first task to get started!</p>
      </div>
    );
  }

  return (
    <ul className="space-y-3">
      {tasks.map((task) => (
        <li
          key={task.id}
          className="flex items-start gap-4 p-4 border rounded-lg hover:shadow-md transition-shadow bg-white"
        >
          {/* Checkbox */}
          <input
            type="checkbox"
            checked={task.completed}
            onChange={() => handleToggle(task)}
            disabled={loadingId === task.id || isPending}
            className="w-5 h-5 mt-1 cursor-pointer disabled:opacity-50"
          />

          {/* Task Content */}
          <div className="flex-1 min-w-0">
            <h3
              className={`text-lg font-medium ${
                task.completed
                  ? "line-through text-gray-400"
                  : "text-gray-900"
              }`}
            >
              {task.title}
            </h3>

            {task.description && (
              <p
                className={`text-sm mt-1 ${
                  task.completed ? "text-gray-400" : "text-gray-600"
                }`}
              >
                {task.description}
              </p>
            )}

            {/* Metadata */}
            <div className="flex flex-wrap gap-2 mt-3">
              <span
                className={`text-xs px-2 py-1 rounded-full font-medium ${getPriorityColor(
                  task.priority
                )}`}
              >
                {task.priority}
              </span>

              {task.tags.map((tag) => (
                <span
                  key={tag}
                  className="text-xs px-2 py-1 bg-blue-100 text-blue-700 rounded-full"
                >
                  {tag}
                </span>
              ))}

              <span className="text-xs text-gray-500 ml-auto">
                {formatTimeAgo(task.created_at)}
              </span>
            </div>
          </div>

          {/* Actions */}
          <button
            onClick={() => handleDelete(task.id)}
            disabled={loadingId === task.id || isPending}
            className="px-3 py-2 text-sm text-red-600 hover:bg-red-50 rounded-lg transition-colors disabled:opacity-50"
          >
            {loadingId === task.id ? "..." : "Delete"}
          </button>
        </li>
      ))}
    </ul>
  );
}
