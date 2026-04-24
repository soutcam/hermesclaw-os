export type Tenant = { id: string; name: string };
export type Workspace = { id: string; tenantId: string; name: string };
export type Task = { id: string; title: string; status: string };
export type Approval = { id: string; status: string; reason: string };
export type Runtime = { id: string; provider: string; status: string };
