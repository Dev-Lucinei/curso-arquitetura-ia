import { defineAction, z, type ActionsModule } from "@hatch/space-sdk";
import { eq } from "drizzle-orm";
import * as schema from "./schema";

// Learner progress for the course (Capítulos 1 a 15), stored as one JSON document in a
// single row (id = 1). The client owns the shape; the server only
// persists and returns it, so the chapter can evolve without migrations.
export const Actions = {
  getProgress: defineAction({
    description:
      "Returns the saved course progress (Capítulos 1 a 15: answers, diary, ficha, SPEC, labs, checklists) as JSON, or null on first visit.",
    request: z.object({}),
    response: z.object({
      stateJson: z.string().nullable(),
      updatedAt: z.string().nullable(),
    }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      const rows = await db
        .select()
        .from(schema.progress)
        .where(eq(schema.progress.id, 1))
        .limit(1);
      const row = rows[0];
      return {
        stateJson: row ? row.stateJson : null,
        updatedAt: row ? row.updatedAt.toISOString() : null,
      };
    },
  }),

  saveProgress: defineAction({
    description:
      "Saves the full course progress JSON (all chapters), replacing the previous state.",
    request: z.object({ stateJson: z.string().min(2).max(200_000) }),
    response: z.object({ updatedAt: z.string() }),
    async handler(ctx, args) {
      const db = ctx.db<typeof schema>();
      const now = new Date();
      await db
        .insert(schema.progress)
        .values({ id: 1, stateJson: args.stateJson, updatedAt: now })
        .onConflictDoUpdate({
          target: schema.progress.id,
          set: { stateJson: args.stateJson, updatedAt: now },
        });
      return { updatedAt: now.toISOString() };
    },
  }),

  resetProgress: defineAction({
    description: "Erases all saved course progress so all chapters start over.",
    request: z.object({}),
    response: z.object({ ok: z.boolean() }),
    async handler(ctx) {
      const db = ctx.db<typeof schema>();
      await db.delete(schema.progress).where(eq(schema.progress.id, 1));
      ctx.invalidateQueries();
      return { ok: true };
    },
  }),
} satisfies ActionsModule;
