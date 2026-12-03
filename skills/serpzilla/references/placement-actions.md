# Placement Actions and Statuses

**When to read this:** whenever you are about to call `perform_placement_action`. Every action has a precondition (the placement's current status) and a money effect, so explain it and get the user's explicit approval first — see the spending rules in the skill.

All actions go through one tool:

```
perform_placement_action(placement_ids=[PLACEMENT_ID, ...], action="ACTION_NAME")
```

`placement_ids` is a list; you can act on several placements at once, but only when every one of them is in a status the action accepts.

## Advertiser Actions

| Action | What it does | From status(es) | To status | Notes |
|---|---|---|---|---|
| `approve_seo` | Approve a placement after reviewing the live page; marks it completed | `STATUS_PLACEMENT_CHECK` | `STATUS_APPROVED` | Only in the final check stage. Check the live page (`href`, `rel`) before approving |
| `approve_content_seo` | Accept the content provided by the webmaster | `STATUS_ON_CONTENT_APPROVAL`, `STATUS_PLACEMENT_ARBITRATION` | `STATUS_ON_PLACEMENT_GUARANTEED` | Usually for `review`, `link`, or `archive` formats |
| `approve_from_arbitration_seo` | Approve a placement that went to arbitration | `STATUS_PLACEMENT_ARBITRATION` | `STATUS_APPROVED` | Try to resolve with the webmaster first |
| `cancel_from_on_placement_seo` | Cancel before the webmaster has published | `STATUS_ON_PLACEMENT` | `STATUS_REJECTED` | Available only 1–72 hours after the placement entered `STATUS_ON_PLACEMENT` |
| `cancel_from_improve_seo` | Cancel while the webmaster is reworking the content | `STATUS_PLACEMENT_IMPROVE` | `STATUS_REJECTED` | Only after more than 15 days in `STATUS_PLACEMENT_IMPROVE` |
| `cancel_seo` | Generic cancellation when the process has stalled | `STATUS_MODER`, `STATUS_CLARIFICATION`, `STATUS_ON_PLACEMENT_GUARANTEED`, `STATUS_NEED_APPROVE` | `STATUS_REJECTED` | Guaranteed placements need a timeout condition first |
| `terminate_seo` | Request removal of an approved, live link | `STATUS_APPROVED` | `STATUS_TO_TERMINATE` | The link is removed after the webmaster acts on the request |

## Rental Actions

Use the current placement status and confirm the action is available in the current tool schema. Explain the effect and get approval before acting.

| Action | When to use it | Effect |
|---|---|---|
| `sleep_manual_seo` | Pause an active rental (`STATUS_APPROVED` or `STATUS_ERROR`) | Pauses the link and its billing (manual freeze) |
| `unsleep_manual_seo` | Resume a rental frozen manually (`STATUS_SLEEP_MANUAL`) or for billing (`STATUS_SLEEP_BILLING`) | Reactivates the link and resumes charges. Check the monthly rate and account balance first |
| `order_change_links_texts_seo` | Request an anchor change on an active block rental (Serpzilla Niche Edits, `STATUS_APPROVED`) | Sends the request for publisher review (`STATUS_CHANGE_REQUESTED`) |

`perform_placement_action` accepts an action and placement IDs. It has no field for the replacement text. If the user needs to submit exact new wording, use the Serpzilla web interface to enter it.

## Other Actions in the Tool List

These actions appear in the tool schema. Confirm their preconditions and money effects before offering to run them, and get explicit approval.

| Action | Likely purpose (from its name) |
|---|---|
| `force_billing_seo` | Force billing of a placement |
| `cancel_order_change_links_seo` | Cancel a requested link change |
| `price_changing_action_accept_seo` | Accept a price change proposed for a placement |
| `delete_draft_seo` | Delete a draft placement (for example one waiting for payment) |
| `buy_from_buy_fail_seo` | Retry buying a placement in `STATUS_BUY_FAIL` |
| `delete_from_buy_fail_seo` | Delete a placement in `STATUS_BUY_FAIL` |
| `guarantee_wm`, `accept_order_change_links_wm`, `price_changing_action_reject_wm` | Webmaster-side actions; an advertiser account normally does not use them |

`buy_from_buy_fail_seo` spends money like a purchase: it needs a fresh estimate and approval, and the "do not retry automatically" rule still applies.

## Workflow Notes

- **Guaranteed placements** (`STATUS_ON_PLACEMENT_GUARANTEED`) are those where the webmaster confirmed they will complete the work. Actions on them have stricter timeouts.
- **Arbitration** (`STATUS_PLACEMENT_ARBITRATION`) is the dispute state. Try to resolve with the webmaster first; if unresolved, use `approve_from_arbitration_seo` or let the moderator decide.

Example — cancel a placement stuck in "on placement":

```
perform_placement_action(placement_ids=[12345], action="cancel_from_on_placement_seo")
```

## Statuses

| Status | Meaning |
|---|---|
| `STATUS_PHANTOM` | Initial ghost state before any processing |
| `STATUS_CREATING` | Placement is being created in subsystems |
| `STATUS_NEED_APPROVE` | Awaiting the advertiser's approval (auto-buyer mode) |
| `STATUS_MODER` | In moderation |
| `STATUS_CLARIFICATION` | The webmaster asked for clarification |
| `STATUS_ON_PLACEMENT` | Webmaster is expected to place the link |
| `STATUS_ON_PLACEMENT_GUARANTEED` | Webmaster guaranteed the placement |
| `STATUS_ON_CONTENT_APPROVAL` | Content is ready for the advertiser's review |
| `STATUS_PLACEMENT_CHECK` | Live page is being checked by the system |
| `STATUS_PLACEMENT_IMPROVE` | Webmaster must improve the placement |
| `STATUS_PLACEMENT_ARBITRATION` | Dispute resolution in progress |
| `STATUS_APPROVED` | Placement successfully completed |
| `STATUS_TO_TERMINATE` | Link removal requested |
| `STATUS_TERMINATED` | Link removed |
| `STATUS_SLEEP_MANUAL` | Rental paused manually |
| `STATUS_SLEEP_BILLING` | Rental paused for billing |
| `STATUS_CHANGE_REQUESTED` | Link change requested |
| `STATUS_BUY_FAIL` | Purchase attempt failed |
| `STATUS_WAIT_WITHDRAWAL` | Draft waiting for payment |
| `STATUS_REJECTED` | Placement rejected or cancelled |
| `STATUS_DELETED` | Permanently deleted |
