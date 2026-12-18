# GLOSSARY.md Format

## Structure

```md
# {Context Name}

{One or two sentence description of what this context is and why it exists.}

## Language

**Order**:
{One or two sentence description of the term.}
_Avoid_: Purchase, transaction

**Invoice**:
A request for payment for an **Order**, sent to its **Customer** after delivery.
_Avoid_: Bill, payment request

**Customer**:
A person or organization that places an **Order**.
_Avoid_: Client, buyer, account
```

## Rules

- **Be opinionated.** Pick the canonical term and list rejected synonyms under `_Avoid_`. If there is no synonym to avoid and no boundary to draw with a neighbour, skip the entry.
- **Keep definitions tight.** One or two sentences max — define what it *is*, not what it does.
- **Bold other glossary terms inside a definition.** Write `**Order**` and let the surrounding sentence express the relationship.
- **Project-context terms only.** Exclude general programming concepts (timeouts, error types, utility patterns) and never add code identifiers, UI states, config keys, build steps, or lane mechanics.
- **Default to zero new terms.** Before adding, name two maintainers who could disagree on the word or the synonym it prevents.
- **Readable in one pass.** Past ~50 product terms, merge or prune before adding.
- **Group under subheadings** when natural clusters emerge; otherwise keep a flat list.

## Single vs multi-context repos

**Single context (most repos):** one root `GLOSSARY.md`.

**Multiple bounded contexts:** a root `GLOSSARY-MAP.md` lists contexts, locations, and relationships:

```md
# Glossary Map

## Contexts

- [Ordering](./src/ordering/GLOSSARY.md): receives and tracks customer orders
- [Billing](./src/billing/GLOSSARY.md): generates invoices and processes payments
- [Fulfillment](./src/fulfillment/GLOSSARY.md): manages warehouse picking and shipping

## Relationships

- **Ordering → Fulfillment**: Ordering emits `OrderPlaced` events; Fulfillment consumes them to start picking
- **Fulfillment → Billing**: Fulfillment emits `ShipmentDispatched` events; Billing consumes them to generate invoices
- **Ordering ↔ Billing**: Shared types for `CustomerId` and `Money`
```

A topic split (e.g. product language vs build/lane vocabulary) is **not** a bounded context; keep build/lane terms in their owning doc.

Inference: `GLOSSARY-MAP.md` present → multi-context (infer the relevant context, ask if unclear); root `GLOSSARY.md` only → single context; neither → create root `GLOSSARY.md` lazily on first qualifying term.
