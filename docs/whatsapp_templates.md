# WhatsApp Message Templates — Submission Checklist

These are the templates Roperb needs Meta to approve. They block **Phase 7
(reminders + follow-ups)**, so submit on day 1. Approval typically takes
1–7 days.

## How to submit

1. Go to **Meta Business Suite → WhatsApp Manager → Account tools → Message templates**.
2. For each template below: click **Create template**, paste the body, and
   pick the listed **category** + **language**.
3. After approval, copy each template's `name` into the `whatsapp_templates`
   table (we'll create that in Phase 7) and store the Meta-assigned ID.

## Naming convention

`<purpose>_<variant>` — all lowercase, snake_case, ≤ 512 chars.
Examples: `appointment_reminder_24h`, `booking_confirmation_v1`.

## Templates

### 1. `appointment_reminder_24h`
- **Category:** UTILITY
- **Language:** en
- **Body:**
  ```
  Hi {{1}}, this is a friendly reminder of your appointment at Roperb Dental Clinic tomorrow, {{2}} at {{3}}. Reply YES to confirm or call us to reschedule.
  ```
- **Parameters:** `{{1}}` = customer first name, `{{2}}` = date (e.g., "Tue 12 May"), `{{3}}` = time (e.g., "2:30 PM").
- **Used by:** `app/queue/jobs/reminders.py` (24h before `bookings.scheduled_at`).

### 2. `booking_confirmation_v1`
- **Category:** UTILITY
- **Language:** en
- **Body:**
  ```
  Thanks {{1}}! Your appointment for {{2}} is confirmed for {{3}} at {{4}}. We'll send a reminder the day before. Reply HELP if you need anything.
  ```
- **Parameters:** `{{1}}` name, `{{2}}` service, `{{3}}` date, `{{4}}` time.
- **Used by:** `services/booking.py` if confirmation sends >24h after the
  customer's last inbound message (rare but possible).

### 3. `post_visit_followup`
- **Category:** MARKETING
- **Language:** en
- **Body:**
  ```
  Hi {{1}}, hope your visit at Roperb Dental Clinic went well. We'd love your feedback — would you mind sharing how it went? Reply with a quick note or stars 1–5.
  ```
- **Parameters:** `{{1}}` name.
- **Used by:** `app/queue/jobs/followups.py` (24h after `bookings.scheduled_at`,
  if `status='completed'`).

### 4. `reschedule_notification`
- **Category:** UTILITY
- **Language:** en
- **Body:**
  ```
  Hi {{1}}, your appointment has been rescheduled to {{2}} at {{3}}. If this doesn't work, reply RESCHEDULE and we'll find another time.
  ```
- **Parameters:** `{{1}}` name, `{{2}}` new date, `{{3}}` new time.
- **Used by:** `services/booking.py::reschedule()` — staff or bot triggers.

### 5. `reengagement_check_in` *(optional, defer if needed)*
- **Category:** MARKETING
- **Language:** en
- **Body:**
  ```
  Hi {{1}}, it's been a while since your last visit at Roperb. It's a great time to schedule your next check-up. Reply BOOK and we'll find a slot.
  ```
- **Parameters:** `{{1}}` name.
- **Used by:** future re-engagement campaign (out of scope for v1; submit
  anyway since it's free and approval takes a week).

## Compliance notes

- **UTILITY** templates can be sent for any active booking-related event without extra opt-in. Safer category — use it whenever the message is transactional.
- **MARKETING** templates require the customer to have an active marketing opt-in. Track opt-in/opt-out as a column on `customers` (Phase 3 stretch).
- All templates must be in the customer's preferred language. v1 is English-only; multi-lingual templates are a v2 problem.
- Avoid promotional language ("Book now!", "Limited offer!") in UTILITY templates — Meta will reject them.

## Tracking

Once approved, each template gets a row in the `whatsapp_templates` table
(created in Phase 7) with: `name`, `category`, `language`, `body`,
`status='approved'`, `meta_template_id`, `approved_at`.
