'use client';

import ProtectedRoute from '@/components/auth/ProtectedRoute';
import Sidebar from '@/components/ui/Sidebar';
import ChatWindow from '@/components/chat/ChatWindow';

export default function ChatPage() {
  return (
    <ProtectedRoute>
      <div className="flex">
        <Sidebar />
        <main className="flex-1">
          <div className="p-4 border-b bg-white">
            <h1 className="text-xl font-bold">Chat Inteligente</h1>
          </div>
          <ChatWindow />
        </main>
      </div>
    </ProtectedRoute>
  );
}
