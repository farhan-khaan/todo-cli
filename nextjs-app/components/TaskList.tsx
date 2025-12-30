/**
 * Task List Component
 * Displays all tasks with interactive features
 */

"use client";

import { Task, formatTimeAgo, getPriorityColor } from "@/lib/api";
import { updateTask, deleteTask } from "@/actions/tasks";
import { useState, useTransition } from "react";

interface TaskListProps {
  tasks: Task[];
}

export default function TaskList({ tasks }: TaskListProps) {
  const [loadingId, setLoadingId] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const handleToggle = async (task: Task) => {
    setLoadingId(task.id);
    startTransition(async () => {
      const result = await updateTask(task.id, {
        completed: !task.completed,
      });
      if (!result.success) {
        alert(`Error: ${result.error}`);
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
        alert(`Error: ${result.error}`);
      }
      setLoadingId(null);
    });
  };

  if (tasks.length === 0) {
    return (
      <div className="text-center py-16 bg-gray-50 rounded-lg border-2 border-dashed">
        <div className="text-6xl mb-4">📋</div>
        <h3 className="text-xl font-semibold text-gray-700 mb-2">
          No tasks yet
        </h3>
        <p className="text-gray-500">
          Create your first task to get started!
        </p>
      </div>
    );
  }

  return (
    <ul className="space-y-3">
      {tasks.map((task) => (
        <li
          key={task.id}
          className={`
            group relative
            flex items-start gap-4 p-4 
            bg-white border-2 rounded-lg 
            transition-all duration-200
            hover:shadow-md hover:border-blue-300
            ${task.completed ? "opacity-60" : ""}
          `}
        >
          {/* Checkbox */}
          <div className="flex-shrink-0 pt-1">
            <input
              type="checkbox"
              checked={task.completed}
              onChange={() => handleToggle(task)}
              disabled={loadingId === task.id || isPending}
              className="w-5 h-5 rounded border-gray-300 text-blue-600 
                       focus:ring-2 focus:ring-blue-500 focus:ring-offset-2
                       cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
            />
          </div>

          {/* Task Content */}
          <div className="flex-1 min-w-0">
            {/* Title */}
            <h3
              className={`
                text-lg font-semibold mb-1
                ${
                  task.completed
                    ? "line-through text-gray-400"
                    : "text-gray-900"
                }
              `}
            >
              {task.title}
            </h3>

            {/* Description */}
            {task.description && (
              <p
                className={`
                  text-sm mb-2 line-clamp-2
                  ${task.completed ? "text-gray-400" : "text-gray-600"}
                `}
              >
                {task.description}
              </p>
            )}

            {/* Metadata */}
            <div className="flex flex-wrap items-center gap-2">
              {/* Priority Badge */}
              <span
                className={`
                  inline-flex items-center px-2.5 py-0.5 
                  rounded-full text-xs font-medium border
                  ${getPriorityColor(task.priority)}
                `}
              >
                {task.priority}
              </span>

              {/* Tags */}
              {task.tags.map((tag) => (
                <span
                  key={tag}
                  className="inline-flex items-center px-2.5 py-0.5 
                           rounded-full text-xs font-medium
                           bg-blue-100 text-blue-700 border border-blue-200"
                >
                  #{tag}
                </span>
              ))}

              {/* Time */}
              <span className="text-xs text-gray-500 ml-auto">
                {formatTimeAgo(task.created_at)}
              </span>
            </div>
          </div>

          {/* Delete Button */}
          <button
            onClick={() => handleDelete(task.id)}
            disabled={loadingId === task.id || isPending}
            className="
              flex-shrink-0
              opacity-0 group-hover:opacity-100
              transition-opacity duration-200
              px-3 py-2 rounded-lg
              text-sm font-medium
              text-red-600 hover:bg-red-50
              disabled:opacity-50 disabled:cursor-not-allowed
            "
            aria-label="Delete task"
          >
            {loadingId === task.id ? "..." : "🗑️"}
          </button>
        </li>
      ))}
    </ul>
  );
}
