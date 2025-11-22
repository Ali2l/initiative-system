'use client';

import { useAuth } from '@/contexts/AuthContext';
import Link from 'next/link';

export default function Navbar() {
  const { user, logout } = useAuth();

  const getLinks = () => {
    if (!user) return [];

    if (user.role === 'END_USER') {
      return [
        { href: '/dashboard', label: 'My Proposals' },
        { href: '/proposals/new', label: 'New Proposal' },
      ];
    } else if (user.role === 'SDAIA_REVIEWER') {
      return [
        { href: '/reviewer/dashboard', label: 'Dashboard' },
        { href: '/reviewer/review-queue', label: 'Review Queue' },
        { href: '/reviewer/assignments', label: 'My Assignments' },
      ];
    } else if (user.role === 'SERVICE_PROVIDER') {
      return [
        { href: '/provider/dashboard', label: 'Dashboard' },
        { href: '/provider/opportunities', label: 'Opportunities' },
        { href: '/provider/my-proposals', label: 'My Proposals' },
      ];
    }
    return [];
  };

  if (!user) return null;

  return (
    <nav className="bg-indigo-600">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <h1 className="text-white font-bold text-lg">Innovation Platform</h1>
            </div>
            <div className="ml-10 flex items-baseline space-x-4">
              {getLinks().map((link) => (
                <Link
                  key={link.href}
                  href={link.href}
                  className="text-white hover:bg-indigo-700 px-3 py-2 rounded-md text-sm font-medium"
                >
                  {link.label}
                </Link>
              ))}
            </div>
          </div>
          <div className="flex items-center">
            <span className="text-white text-sm mr-4">
              {user.full_name} ({user.role.replace('_', ' ')})
            </span>
            <button
              onClick={logout}
              className="text-white hover:bg-indigo-700 px-3 py-2 rounded-md text-sm font-medium"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </nav>
  );
}
