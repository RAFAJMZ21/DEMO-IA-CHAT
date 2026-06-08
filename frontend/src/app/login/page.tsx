import LoginForm from '@/components/auth/LoginForm';

export default function LoginPage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-gray-100">
      <div className="bg-white rounded-2xl shadow-lg p-8 w-full max-w-md">
        <div className="text-center mb-8">
          <h1 className="text-2xl font-bold text-primary">Chat Reportes IA</h1>
          <p className="text-gray-500 text-sm mt-1">Inicie sesión para continuar</p>
        </div>
        <LoginForm />
        <div className="mt-6 p-3 bg-gray-50 rounded-lg text-xs text-gray-500">
          <p><strong>Demo:</strong> admin@empresa.com / Admin123!</p>
        </div>
      </div>
    </div>
  );
}
