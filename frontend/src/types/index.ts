export enum UserRole {
  END_USER = "END_USER",
  SDAIA_REVIEWER = "SDAIA_REVIEWER",
  SERVICE_PROVIDER = "SERVICE_PROVIDER",
}

export enum ProposalStatus {
  DRAFT = "DRAFT",
  SUBMITTED = "SUBMITTED",
  UNDER_REVIEW = "UNDER_REVIEW",
  ASSIGNED_TO_SDAIA = "ASSIGNED_TO_SDAIA",
  SENT_TO_PROVIDERS = "SENT_TO_PROVIDERS",
  PROPOSALS_RECEIVED = "PROPOSALS_RECEIVED",
  AWARDED = "AWARDED",
  CLOSED = "CLOSED",
}

export enum RoutingDecision {
  SDAIA_INTERNAL = "SDAIA_INTERNAL",
  SERVICE_PROVIDERS = "SERVICE_PROVIDERS",
}

export enum ProviderProposalStatus {
  DRAFT = "DRAFT",
  SUBMITTED = "SUBMITTED",
  AWARDED = "AWARDED",
  NOT_SELECTED = "NOT_SELECTED",
}

export interface User {
  id: number;
  email: string;
  full_name: string;
  role: UserRole;
  organization_id?: number;
  organization_name?: string;
  national_id?: string;
}

export interface Proposal {
  id: number;
  title: string;
  description: string;
  objectives: string;
  scope: string;
  requirements?: string;
  preferred_handler?: string;
  status: ProposalStatus;
  submitted_by: number;
  organization_id: number;
  assigned_to?: number;
  created_at: string;
  submitted_at?: string;
  updated_at?: string;
  submitter_name?: string;
  organization_name?: string;
  assignee_name?: string;
  attachments?: ProposalAttachment[];
  provider_proposals_count?: number;
}

export interface ProposalAttachment {
  id: number;
  proposal_id: number;
  filename: string;
  original_filename: string;
  file_path: string;
  file_size?: number;
  content_type?: string;
  uploaded_at: string;
}

export interface Review {
  id: number;
  proposal_id: number;
  reviewer_id: number;
  strategic_alignment?: string;
  feasibility?: string;
  innovation_level?: string;
  notes?: string;
  routing_decision?: RoutingDecision;
  selected_providers?: number[];
  reviewed_at: string;
  reviewer_name?: string;
}

export interface ProviderProposal {
  id: number;
  proposal_id: number;
  provider_id: number;
  technical_approach: string;
  cost_estimate?: number;
  timeline_estimate?: string;
  additional_notes?: string;
  status: ProviderProposalStatus;
  submitted_at: string;
  updated_at?: string;
  provider_name?: string;
  provider_organization?: string;
  proposal_title?: string;
  is_awarded?: boolean;
}

export interface Award {
  id: number;
  proposal_id: number;
  provider_proposal_id: number;
  award_notes?: string;
  awarded_at: string;
  provider_name?: string;
  provider_organization?: string;
  proposal_title?: string;
}
