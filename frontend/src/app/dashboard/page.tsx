'use client';

import { useEffect, useState } from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { useRouter } from 'next/navigation';
import { Proposal, ProposalStatus } from '@/types';
import { proposalsAPI } from '@/lib/api';
import Navbar from '@/components/Navbar';
import StatusBadge from '@/components/StatusBadge';
import Link from 'next/link';

export default function DashboardPage() {
  const { user, loading: authLoading } = useAuth();
  const router = useRouter();
  const [proposals, setProposals] = useState<Proposal[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    if (!authLoading && !user) {
      router.push('/login');
    } else if (user && user.role !== 'END_USER') {
      router.push('/login');
    } else if (user) {
      loadProposals();
    }
  }, [user, authLoading, router]);

  const loadProposals = async () => {
    try {
      const response = await proposalsAPI.list();
      setProposals(response.data);
    } catch (err: any) {
      setError('Failed to load proposals');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id: number) => {
    if (!confirm('Are you sure you want to delete this draft?')) return;

    try {
      await proposalsAPI.delete(id);
      loadProposals();
    } catch (err: any) {
      alert('Failed to delete proposal');
    }
  };

  if (authLoading || loading) {
    return <div className="flex justify-center items-center min-h-screen">Loading...</div>;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="flex justify-between items-center mb-6">
            <h1 className="text-2xl font-bold text-gray-900">My Proposals</h1>
            <Link
              href="/proposals/new"
              className="inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-indigo-600 hover:bg-indigo-700"
            >
              + New Proposal
            </Link>
          </div>

          {error && (
            <div className="bg-red-50 border border-red-200 text-red-800 px-4 py-3 rounded mb-4">
              {error}
            </div>
          )}

          <div className="bg-white shadow overflow-hidden sm:rounded-md">
            {proposals.length === 0 ? (
              <div className="text-center py-12">
                <p className="text-gray-500">No proposals yet. Create your first proposal!</p>
              </div>
            ) : (
              <ul className="divide-y divide-gray-200">
                {proposals.map((proposal) => (
                  <li key={proposal.id}>
                    <div className="px-4 py-4 sm:px-6 hover:bg-gray-50">
                      <div className="flex items-center justify-between">
                        <div className="flex-1">
                          <div className="flex items-center justify-between">
                            <p className="text-sm font-medium text-indigo-600 truncate">
                              {proposal.title}
                            </p>
                            <div className="ml-2 flex-shrink-0">
                              <StatusBadge status={proposal.status} />
                            </div>
                          </div>
                          <div className="mt-2">
                            <p className="text-sm text-gray-500 line-clamp-2">
                              {proposal.description}
                            </p>
                          </div>
                          <div className="mt-2 flex items-center text-sm text-gray-500">
                            <span>
                              Created: {new Date(proposal.created_at).toLocaleDateString()}
                            </span>
                            {proposal.submitted_at && (
                              <span className="ml-4">
                                Submitted: {new Date(proposal.submitted_at).toLocaleDateString()}
                              </span>
                            )}
                          </div>
                        </div>
                      </div>
                      <div className="mt-4 flex space-x-3">
                        <Link
                          href={`/proposals/${proposal.id}`}
                          className="text-sm text-indigo-600 hover:text-indigo-900"
                        >
                          View Details
                        </Link>
                        {proposal.status === ProposalStatus.DRAFT && (
                          <>
                            <Link
                              href={`/proposals/${proposal.id}/edit`}
                              className="text-sm text-indigo-600 hover:text-indigo-900"
                            >
                              Edit
                            </Link>
                            <button
                              onClick={() => handleDelete(proposal.id)}
                              className="text-sm text-red-600 hover:text-red-900"
                            >
                              Delete
                            </button>
                          </>
                        )}
                      </div>
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
