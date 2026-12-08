// PROTOTYPE STUB: no backend. Everything is stored in this browser's localStorage.
/* eslint-disable @typescript-eslint/no-explicit-any */
type Row = Record<string, any>;
const read = (k: string): Row[] => {
  try { return JSON.parse(localStorage.getItem(`proto:${k}`) || "[]"); } catch { return []; }
};
const write = (k: string, v: Row[]) => {
  try { localStorage.setItem(`proto:${k}`, JSON.stringify(v)); } catch { /* storage unavailable */ }
};

function from(table: string) {
  const filters: [string, unknown][] = [];
  const q: any = {
    select: () => q,
    order: () => q,
    eq: (col: string, val: unknown) => { filters.push([col, val]); return q; },
    upsert: async (row: Row, opts?: { onConflict?: string }) => {
      const keys = (opts?.onConflict ?? "id").split(",");
      const rest = read(table).filter((r) => !keys.every((k) => r[k] === row[k]));
      write(table, [row, ...rest]);
      return { data: null, error: null };
    },
    then: (ok: any, fail: any) =>
      Promise.resolve({ data: read(table).filter((r) => filters.every(([c, v]) => r[c] === v)), error: null }).then(ok, fail),
  };
  return q;
}

async function rpc(name: string, a: Row = {}): Promise<{ data: any; error: { message: string } | null }> {
  const key = `notes:${a._code}`;
  if (name === "collab_list_notes") return { data: read(key), error: null };
  if (name === "collab_upsert_note") {
    const note = { id: a._id, text: a._text, color: a._color, author: a._author, updated_at: new Date().toISOString() };
    const rows = read(key);
    write(key, rows.some((r) => r.id === a._id) ? rows.map((r) => (r.id === a._id ? note : r)) : [...rows, note]);
  }
  if (name === "collab_delete_note") write(key, read(key).filter((r) => r.id !== a._id));
  return { data: true, error: null };
}

function channel(_name?: string, _opts?: unknown) {
  let name = "You";
  let sync: (() => void) | undefined;
  const ch: any = {
    on: (type: string, _f: unknown, cb: () => void) => { if (type === "presence") sync = cb; return ch; },
    subscribe: (cb: (s: string) => void) => { setTimeout(() => cb("SUBSCRIBED"), 0); return ch; },
    track: async (m: { name: string }) => { name = m.name; sync?.(); },
    presenceState: () => ({ me: [{ name }] }),
    send: async () => "ok",
  };
  return ch;
}

export const supabase: any = { from, rpc, channel, removeChannel: async (_c?: unknown) => "ok" };
