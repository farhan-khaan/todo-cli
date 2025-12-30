/**
 * Server Actions for Tasks
 * 
 * Usage in components:
 *   import { createTask, getTasks } from "@/actions/tasks";
 *   const tasks = await getTasks();
 */

"use server";

import { revalidatePath } from "next/cache";
import { TaskAPI, TaskCreate, TaskUpdate, APIError } from "@/lib/api";

// Import your auth library
// import { auth } from "@/lib/auth";

/**
 * Get authenticated API instance
 * Replace with your actual auth logic
 */
async function getAPI(): Promise<TaskAPI> {
  // Example with BetterAuth:
  // const session = await auth.api.getSession();
  // if (!session) {
  //   throw new Error("Not authenticated");
  // }
  // return new TaskAPI(session.token);

  // For development/testing, you can hardcode a token:
  const token = process.env.DEV_TOKEN; // Remove in production!
  return new TaskAPI(token);
}

/**
 * Create a new task
 */
export async function createTask(data: TaskCreate) {
  try {
    const api = await getAPI();
    const task = await api.createTask(data);
    revalidatePath("/tasks");
    return { success: true, data: task };
  } catch (error) {
    if (error instanceof APIError) {
      return { success: false, error: error.message };
    }
    return { success: false, error: "Failed to create task" };
  }
}

/**
 * Get all tasks
 */
export async function getTasks() {
  try {
    const api = await getAPI();
    return await api.getTasks();
  } catch (error) {
    console.error("Failed to get tasks:", error);
    throw error;
  }
}

/**
 * Get a specific task
 */
export async function getTask(id: string) {
  try {
    const api = await getAPI();
    return await api.getTask(id);
  } catch (error) {
    console.error("Failed to get task:", error);
    throw error;
  }
}

/**
 * Update a task
 */
export async function updateTask(id: string, data: TaskUpdate) {
  try {
    const api = await getAPI();
    const task = await api.updateTask(id, data);
    revalidatePath("/tasks");
    revalidatePath(`/tasks/${id}`);
    return { success: true, data: task };
  } catch (error) {
    if (error instanceof APIError) {
      return { success: false, error: error.message };
    }
    return { success: false, error: "Failed to update task" };
  }
}

/**
 * Delete a task
 */
export async function deleteTask(id: string) {
  try {
    const api = await getAPI();
    await api.deleteTask(id);
    revalidatePath("/tasks");
    return { success: true };
  } catch (error) {
    if (error instanceof APIError) {
      return { success: false, error: error.message };
    }
    return { success: false, error: "Failed to delete task" };
  }
}

/**
 * Toggle task completion
 */
export async function toggleTaskComplete(id: string, completed: boolean) {
  return updateTask(id, { completed });
}

/**
 * Mark task as completed
 */
export async function completeTask(id: string) {
  return updateTask(id, { completed: true });
}

/**
 * Mark task as incomplete
 */
export async function uncompleteTask(id: string) {
  return updateTask(id, { completed: false });
}

/**
 * Update task priority
 */
export async function updateTaskPriority(
  id: string,
  priority: "low" | "medium" | "high"
) {
  return updateTask(id, { priority });
}
