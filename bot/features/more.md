# More features

## Processed Ice buyback

With `ICE_BUYBACK_PRICE` and `GAME_DATABASE_URL` set, players sell Processed Ice on the in-game CHOAM exchange and the bot buys it. Once a minute, on shard 0, it buys every player listing that asks the price or less per unit, cheapest first (100 listings a sweep), and pays the asking price. The seller collects the Solari at the exchange ("Take Solari"), as with the RedBlink Console's market bot. Listings above the price stay up.

The Console's market bot never buys Processed Ice, so this is the bot's own purchase and the two can't collide. It works like the Console's: in one transaction it adds the seller's payment and removes the listing and its item. It writes to the game database and takes no backup first, so keep the server's scheduled backups on.

- `ICE_BUYBACK_PRICE`: most Solari per unit. Empty, `0` or `off` turns the buyback off.
- `GAME_DATABASE_URL`: the game server's PostgreSQL database, reachable from the bot. This is not `DATABASE_URL`.

No tables or columns are added. The database user needs these rights on the existing exchange tables:

```sql
GRANT USAGE ON SCHEMA dune TO ice_buyback;
GRANT SELECT, INSERT, UPDATE, DELETE ON dune.dune_exchange_orders, dune.dune_exchange_sell_orders TO ice_buyback;
GRANT INSERT ON dune.dune_exchange_fulfilled_orders TO ice_buyback;
GRANT SELECT, DELETE ON dune.items TO ice_buyback;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA dune TO ice_buyback;
```

To use the dashboard's `arrakis_readonly` login, give the same grants to it instead of `ice_buyback`. Its default of read-only transactions can stay: the buyback asks for a writable one itself. That login can then change the exchange tables and delete items, so it is no longer read-only for anyone who has its password.

To test without changing anything, set the two settings in `.env`, then run `npm run build` and `npm run ice:dry-run`. It does every step and rolls it back. List a small stack first, or the write rights are not exercised.

Before choosing a price, check what Glacial Ice costs from vendors: it refines 1:1 into Processed Ice, so a price above that cost is free money. Purchases are written to the bot's log.

