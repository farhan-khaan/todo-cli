/**
 * 404 Not Found Page
 */

import Link from "next/link";

export default function NotFound() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 to-gray-700 flex items-center justify-center p-4">
      <div className="text-center">
        <div className="text-9xl mb-4">🔍</div>
        <h1 className="text-6xl font-bold text-white mb-4">404</h1>
        <p className="text-2xl text-gray-300 mb-8">
          Oops! Page not found
        </p>
        <Link
          href="/"
          className="inline-block px-8 py-4 bg-blue-600 text-white font-semibold rounded-lg
                   hover:bg-blue-700 transition-colors"
        >
          Go Home
        </Link>
      </div>
    </div>
  );
}
