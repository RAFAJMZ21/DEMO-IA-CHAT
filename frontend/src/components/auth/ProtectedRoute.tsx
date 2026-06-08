'use client';

import { ReactNode, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { getTokens } from '@/lib/auth';

export default function ProtectedRoute({ children }: { children: ReactNode }) {
  const router = useRouter();

  useEffect(() => {
    if (!getTokens()) {
      router.replace('/login');
    }
  }, [router]);

  if (!getTokens()) return null;
  return <>{children}</>;
}
