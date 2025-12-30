/**
 * Home Page - Landing page for the app
 */

import Link from "next/link";

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-600 via-purple-600 to-pink-500 flex items-center justify-center p-4">
      <div className="max-w-4xl w-full">
        {/* Main Card */}
        <div className="bg-white rounded-2xl shadow-2xl p-8 md:p-12">
          {/* Header */}
          <div className="text-center mb-8">
            <div className="text-6xl mb-4">✅</div>
            <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
              Task Manager
            </h1>
            <p className="text-xl text-gray-600">
              Manage your tasks efficiently with our modern task management system
            </p>
          </div>

          {/* Features */}
          <div className="grid md:grid-cols-3 gap-6 mb-8">
            <div className="text-center p-4">
              <div className="text-3xl mb-2">🚀</div>
              <h3 className="font-semibold text-gray-900 mb-2">Fast & Modern</h3>
              <p className="text-sm text-gray-600">
                Built with Next.js 14 and FastAPI for optimal performance
              </p>
            </div>
            <div className="text-center p-4">
              <div className="text-3xl mb-2">🔒</div>
              <h3 className="font-semibold text-gray-900 mb-2">Secure</h3>
              <p className="text-sm text-gray-600">
                JWT authentication ensures your data is protected
              </p>
            </div>
            <div className="text-center p-4">
              <div className="text-3xl mb-2">✨</div>
              <h3 className="font-semibold text-gray-900 mb-2">Beautiful UI</h3>
              <p className="text-sm text-gray-600">
                Clean, responsive design that works on all devices
              </p>
            </div>
          </div>

          {/* CTA */}
          <div className="text-center">
            <Link
              href="/tasks"
              className="inline-block px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 
                       text-white font-semibold rounded-lg text-lg
                       hover:from-blue-700 hover:to-purple-700
                       transform hover:scale-105 transition-all duration-200
                       shadow-lg hover:shadow-xl"
            >
              Get Started →
            </Link>
          </div>

          {/* Stats */}
          <div className="mt-12 pt-8 border-t border-gray-200">
            <div className="grid grid-cols-3 gap-4 text-center">
              <div>
                <div className="text-2xl font-bold text-blue-600">107</div>
                <div className="text-sm text-gray-600">Tests</div>
              </div>
              <div>
                <div className="text-2xl font-bold text-purple-600">94%</div>
                <div className="text-sm text-gray-600">Coverage</div>
              </div>
              <div>
                <div className="text-2xl font-bold text-pink-600">6</div>
                <div className="text-sm text-gray-600">API Endpoints</div>
              </div>
            </div>
          </div>

          {/* Tech Stack */}
          <div className="mt-8 text-center">
            <p className="text-xs text-gray-500 mb-2">Powered by</p>
            <div className="flex flex-wrap justify-center gap-4 text-sm text-gray-600">
              <span className="px-3 py-1 bg-gray-100 rounded-full">Next.js 14</span>
              <span className="px-3 py-1 bg-gray-100 rounded-full">FastAPI</span>
              <span className="px-3 py-1 bg-gray-100 rounded-full">TypeScript</span>
              <span className="px-3 py-1 bg-gray-100 rounded-full">Tailwind CSS</span>
            </div>
          </div>
        </div>

        {/* API Status */}
        <div className="mt-6 text-center">
          <a
            href="http://localhost:8000/api/v1/docs"
            target="_blank"
            rel="noopener noreferrer"
            className="text-white text-sm hover:underline"
          >
            📚 View API Documentation
          </a>
        </div>
      </div>
    </div>
  );
}
