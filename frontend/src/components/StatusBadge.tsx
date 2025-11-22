import { ProposalStatus } from '@/types';
import clsx from 'clsx';

const statusColors: Record<ProposalStatus, string> = {
  [ProposalStatus.DRAFT]: 'bg-gray-100 text-gray-800',
  [ProposalStatus.SUBMITTED]: 'bg-blue-100 text-blue-800',
  [ProposalStatus.UNDER_REVIEW]: 'bg-yellow-100 text-yellow-800',
  [ProposalStatus.ASSIGNED_TO_SDAIA]: 'bg-purple-100 text-purple-800',
  [ProposalStatus.SENT_TO_PROVIDERS]: 'bg-indigo-100 text-indigo-800',
  [ProposalStatus.PROPOSALS_RECEIVED]: 'bg-cyan-100 text-cyan-800',
  [ProposalStatus.AWARDED]: 'bg-green-100 text-green-800',
  [ProposalStatus.CLOSED]: 'bg-gray-100 text-gray-600',
};

const statusLabels: Record<ProposalStatus, string> = {
  [ProposalStatus.DRAFT]: 'Draft',
  [ProposalStatus.SUBMITTED]: 'Submitted',
  [ProposalStatus.UNDER_REVIEW]: 'Under Review',
  [ProposalStatus.ASSIGNED_TO_SDAIA]: 'Assigned to SDAIA',
  [ProposalStatus.SENT_TO_PROVIDERS]: 'Sent to Providers',
  [ProposalStatus.PROPOSALS_RECEIVED]: 'Proposals Received',
  [ProposalStatus.AWARDED]: 'Awarded',
  [ProposalStatus.CLOSED]: 'Closed',
};

export default function StatusBadge({ status }: { status: ProposalStatus }) {
  return (
    <span
      className={clsx(
        'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium',
        statusColors[status]
      )}
    >
      {statusLabels[status]}
    </span>
  );
}
