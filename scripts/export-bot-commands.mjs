// Prints the bot's slash and context menu commands as JSON. Run from a built bot checkout (npm run build first):
//   node ../Arrakis-Control-Documentation/scripts/export-bot-commands.mjs > /tmp/commands.json
import path from "node:path";
import { pathToFileURL } from "node:url";

process.env.DISCORD_SHARD_ID = "0";
const root = process.cwd();
const { ArrakisClient } = await import(pathToFileURL(path.join(root, "dist/src/client/ArrakisClient.js")).href);
const { GatewayIntentBits, SlashCommandBuilder } = await import(pathToFileURL(path.join(root, "node_modules/discord.js/src/index.js")).href);

const client = new ArrakisClient({ intents: [GatewayIntentBits.Guilds] });
await client.stores.get("commands").loadAll();
const toJson = (definition) =>
  typeof definition === "function" ? definition(new SlashCommandBuilder()).toJSON() : definition.toJSON ? definition.toJSON() : definition;
const commands = [];
for (const command of client.stores.get("commands").values()) {
  command.registerApplicationCommands({
    registerChatInputCommand: (definition) => commands.push(toJson(definition)),
    registerContextMenuCommand: (definition) => commands.push({ ctx: true, name: toJson(definition).name }),
  });
}
console.log(JSON.stringify(commands));
await client.destroy();
