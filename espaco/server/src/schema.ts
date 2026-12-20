import { integer, sqliteTable, text } from "drizzle-orm/sqlite-core";

// Single-row learner progress for Capítulo 1: the whole chapter state
// (quiz answers, diary, ficha, checklist) as one JSON document.
export const progress = sqliteTable("progress", {
  id: integer("id").primaryKey(),
  stateJson: text("state_json").notNull(),
  updatedAt: integer("updated_at", { mode: "timestamp_ms" })
    .notNull()
    .$defaultFn(() => new Date()),
});
