# Invitations

Code: `apps/invitation/`, template `templates/invitation/index.html`. The guest pages are in Spanish.

## Create an invitation

In the admin, add an **Invitation**:

| Field | Meaning |
| --- | --- |
| `name` | Guest or family, used in the greeting |
| `n_people` | Number of passes |
| `civil` | Also invite them to the civil ceremony |
| `image` | Their invitation card, stored under `cards/`. Required: the page fails without it |
| `short`, `description` | Not shown on the page |

Send the guest `https://<your-site>/invitation/<id>/`. The admin list shows each invitation's name, ID and whether it is confirmed.

The ID in the address is the only protection: anyone with the link can see and change that RSVP.

## RSVPs

| Guest action | `status` | `not_coming` | `n_people_confirm` |
| --- | --- | --- | --- |
| No answer yet | off | off | 0 |
| Confirms one or more people | on | off | that number |
| Confirms 0, or "No asistiré" | off | on | 0 |

Guests can change their answer at any time.

There is no summary or export: totals have to be counted by hand in the admin. The `Event` model is not connected to invitations.

The venue, dress code and civil ceremony text are written directly in the template.
