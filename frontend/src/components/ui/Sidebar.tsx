'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useAuth } from '@/hooks/useAuth';

const links = [
  { href: '/dashboard', label: 'Dashboard' },
  { href: '/chat', label: 'Chat IA' },
  { href: '/reportes', label: 'Reportes' },
  { href: '/admin/usuarios', label: 'Usuarios', admin: true },
];

export default function Sidebar() {
  const pathname = usePathname();
  const { user, logout } = useAuth();

  return (
    <aside className="w-64 bg-primary-dark text-white min-h-screen p-4 flex flex-col">
      <div className="mb-8">
        <h1 className="text-xl font-bold">Chat Reportes IA</h1>
        <p className="text-xs text-blue-200 mt-1">{user?.email}</p>
        <p className="text-xs text-blue-300">{user?.rol}</p>
      </div>

      <nav className="flex-1 space-y-1">
        {links.map((link) => {
          if (link.admin && user?.rol !== 'Administrador') return null;
          return (
            <Link
              key={link.href}
              href={link.href}
              className={`block px-3 py-2 rounded-lg text-sm ${
                pathname === link.href ? 'bg-white/20' : 'hover:bg-white/10'
              }`}
            >
              {link.label}
            </Link>
          );
        })}
      </nav>

      <button
        onClick={logout}
        className="mt-auto text-sm text-blue-200 hover:text-white text-left px-3 py-2"
      >
        Cerrar sesión
      </button>
    </aside>
  );
}
