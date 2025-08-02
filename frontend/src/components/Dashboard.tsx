import React from "react";
import { BarChart3, TrendingUp, AlertTriangle, Newspaper } from "lucide-react";

const Dashboard: React.FC = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-3">
              <BarChart3 className="h-8 w-8 text-primary-600" />
              <h1 className="text-2xl font-bold text-gray-900">
                AI Macro News Impact Radar
              </h1>
            </div>
            <div className="flex items-center space-x-4">
              <span className="text-sm text-gray-500">
                Last updated: Just now
              </span>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <div className="card">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Newspaper className="h-8 w-8 text-blue-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500">
                  News Articles
                </p>
                <p className="text-2xl font-semibold text-gray-900">1,247</p>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <TrendingUp className="h-8 w-8 text-green-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500">
                  Active Stocks
                </p>
                <p className="text-2xl font-semibold text-gray-900">500</p>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <AlertTriangle className="h-8 w-8 text-yellow-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500">High Impact</p>
                <p className="text-2xl font-semibold text-gray-900">23</p>
              </div>
            </div>
          </div>

          <div className="card">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <BarChart3 className="h-8 w-8 text-purple-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-500">Accuracy</p>
                <p className="text-2xl font-semibold text-gray-900">87.3%</p>
              </div>
            </div>
          </div>
        </div>

        {/* Main Dashboard Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* News Feed */}
          <div className="lg:col-span-2">
            <div className="card">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">
                Latest News Impact Analysis
              </h2>
              <div className="space-y-4">
                <div className="p-4 bg-blue-50 rounded-lg border border-blue-200">
                  <h3 className="font-medium text-blue-900">
                    Fed Signals Potential Rate Cut in Q2 2024
                  </h3>
                  <p className="text-sm text-blue-700 mt-1">
                    Impact: High | Confidence: 92% | Stocks: 15 affected
                  </p>
                </div>
                <div className="p-4 bg-green-50 rounded-lg border border-green-200">
                  <h3 className="font-medium text-green-900">
                    Tech Sector Earnings Beat Expectations
                  </h3>
                  <p className="text-sm text-green-700 mt-1">
                    Impact: Medium | Confidence: 85% | Stocks: 8 affected
                  </p>
                </div>
                <div className="p-4 bg-yellow-50 rounded-lg border border-yellow-200">
                  <h3 className="font-medium text-yellow-900">
                    Oil Prices Surge on Supply Concerns
                  </h3>
                  <p className="text-sm text-yellow-700 mt-1">
                    Impact: Medium | Confidence: 78% | Stocks: 12 affected
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Stock Matches */}
          <div className="lg:col-span-1">
            <div className="card">
              <h2 className="text-lg font-semibold text-gray-900 mb-4">
                Top Stock Matches
              </h2>
              <div className="space-y-3">
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-900">AAPL</p>
                    <p className="text-sm text-gray-500">Apple Inc.</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm font-medium text-green-600">+2.3%</p>
                    <p className="text-xs text-gray-500">95% confidence</p>
                  </div>
                </div>
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-900">MSFT</p>
                    <p className="text-sm text-gray-500">Microsoft Corp.</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm font-medium text-green-600">+1.8%</p>
                    <p className="text-xs text-gray-500">88% confidence</p>
                  </div>
                </div>
                <div className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-900">JPM</p>
                    <p className="text-sm text-gray-500">JPMorgan Chase</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm font-medium text-red-600">-0.9%</p>
                    <p className="text-xs text-gray-500">82% confidence</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
};

export default Dashboard;
