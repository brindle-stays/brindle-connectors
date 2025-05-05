export const meta = {
  name: 'move-connectors',
  description: 'Move connectors: one agent, one worktree and one check for each',
}

const RESULT = {
  type: 'object',
  required: ['name', 'ok'],
  properties: {
    name: { type: 'string' }, ok: { type: 'boolean' }, worry: { type: 'string' } },
}

// The list is fixed here. No agent decides what happens next.
const results = await pipeline(args, name =>
  agent(`Move the connector ${name}.`, {
    label: name, agentType: 'mover', isolation: 'worktree', schema: RESULT }),
)

return results.filter(Boolean)
