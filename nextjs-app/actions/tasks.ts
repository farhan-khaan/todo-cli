/**
 * Server Actions for Tasks
 * Use these in your Server Components and Client Components
 */

"use server";

import { revalidatePath } from "next/cache";
import { TaskAPI, TaskCreate, TaskUpdate, APIError } from "@/lib/api";

/**
 * Get authenticated API instance
 */
async function getAPI(): Promise<TaskAPI> {
  // TODO: Replace with your actual auth logic (BetterAuth)
  // Example:
  // const session = await auth.api.getSession();
  // if (!session) throw new Error("Not authenticated");
  // return new TaskAPI(session.token);

  // For development: Use test token from environment
  const token = process.env.DEV_TOKEN;
  if (!token) {
    throw new Error(
      "No auth token. Set DEV_TOKEN in .env.local or implement BetterAuth"
    );
  }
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
    console.error("[createTask]", error);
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
    console.error("[getTasks]", error);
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
    console.error("[getTask]", error);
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
    console.error("[updateTask]", error);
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
    console.error("[deleteTask]", error);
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
