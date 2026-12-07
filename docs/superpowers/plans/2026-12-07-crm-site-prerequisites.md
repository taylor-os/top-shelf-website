# CRM prerequisites for the four-product site Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make the Top Shelf CRM ready for the redesigned site: no free-audit automation on website leads, a lead alert that no longer says "Gap Finder (free audit)", a website-lead endpoint that keeps the product interests and spend-quiz answers, an AI receptionist and website chat that describe only the four products, and SMS consent captured from the booking form.

**Architecture:** Small changes inside the existing Laravel app. `LifecycleWorkflows::run()` stops creating the house free-audit workflow, and one data migration turns off the copy already live in production. `PublicWebsiteLeadController` gains two validated optional fields that become tags and form-submission payload, plus one extracted static `alertText()` so the text alert is testable. `AiReceptionist::notes()` and the two instruction bases are rewritten from the facts file. `Api\PublicBookingController::book()` gains an optional `sms_consent`.

**Tech Stack:** Laravel 13, PHPUnit Feature tests (class style, `RefreshDatabase`, sqlite `:memory:`), Pint.

**Spec:** `C:\Users\taylo\top-shelf-website-redesign\docs\superpowers\specs\2026-12-06-site-redesign-four-products-design.md`, section 8a (and section 2 decisions, final). Facts: `C:\Users\taylo\Agentic-OS\vault\platter\facts\top-shelf-business-solutions.json`.

**Branch and worktree:** branch `feat/site-four-products-crm`, cut from `origin/main`, in its own worktree `C:\Users\taylo\top-shelf-crm-siteprereq`. Other sessions are working in other `top-shelf-crm` worktrees and branches (the phone phases, usage, new-offer-chat and others): never check out, rebase, merge into, or edit those. Ignore `feat/new-offer-chat` (an older, unmerged AiReceptionist rewrite for the retired Signature offer).

**Order:** this branch must be merged and deployed before the site branch `feat/site-four-products` goes live; until then every Contact form lead starts the free-audit text flow.

## Global Constraints

- Nothing merges to `main` or deploys without Taylor's go. Never touch production or FieldPro production; no command here talks to Railway.
- Claims in the AI's notes come only from the facts file. No em dashes or en dashes in anything a customer or prospect reads (AI text, alert text Taylor reads is internal but keep it dash-free too).
- "Find the gap", never "the leak". No "Signature" plan name.
- The AI never transfers a caller to a person on request; only an extension picked on the keypad reaches a person.
- AI call answering is sold only with the phone line. AI booking is also available from the website chat.
- LedgerPro is a CRM add-on only, not tax advice, no QuickBooks sync.
- Commit and push after each task: `git add <files>`, `git commit -m "<message>" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"`, `git push` (first push: `git push -u origin feat/site-four-products-crm`).
- Test commands: `php artisan test --filter=<TestClass>` per task; `php artisan test` for the full suite; `vendor/bin/pint --dirty` before each commit.
- Never commit `.env`.

## Review Focus

- A house account that already has "New Website Lead → Free Audit" published in production keeps sending audit texts after deploy because only new installs changed. Test: Task 1 `test_migration_retires_a_live_free_audit_workflow`.
- A Contact form lead (source `website-form`) still starting any free-audit run or queuing an outbound audit message. Test: Task 1 `test_a_contact_form_lead_starts_no_audit`.
- Bad `interests` or `spend` values (an unknown product, more than four, a negative, a word) being stored instead of rejected, or a valid lead with neither field failing. Test: Task 3 `test_rejects_bad_interests_and_spend`, `test_a_lead_without_the_new_fields_still_works`.
- The AI notes promising a hand-off to a person, offering AI answering without the phone line, or still pitching an audit or SEO. Test: Task 4 `test_notes_describe_only_the_four_products`.
- The voice receptionist silently changing: `voiceInstructions()` includes `notes()`, so this rewrite changes what callers hear and re-creates the Telnyx assistant on the first call after deploy. Test: Task 4 `test_voice_and_chat_share_the_notes` (and the handoff report names the re-create).

---

### Task 1: Retire the house free-audit workflow

**Files:**
- Modify: `app/Support/Provisioning/LifecycleWorkflows.php`
- Create: `database/migrations/2027_01_10_000100_retire_house_free_audit_workflow.php` (rename to the next free timestamp after the newest file on `origin/main` at build time; newest today is `2027_01_03_000500_add_walk_in_token_to_locations.php`)
- Create: `tests/Feature/FreeAuditRetiredTest.php`
- Modify: `tests/Feature/OwnerConfirmedSendTest.php`, `app/Http/Controllers/PublicWebsiteLeadController.php` (comments that name the free-audit flow only)

**Interfaces:**
- `LifecycleWorkflows::run(): void` no longer calls `freeAuditFlow()`; the private `freeAuditFlow()` method is deleted. `FREE_AUDIT` and `INBOUND_AUDIT` constants, `inboundAuditGraph()` and `haltLiveRuns()` stay (old migrations and the retire migration reference them).
- Migration `up()`: for every house location (`is_house = true`), every `Workflow` named `LifecycleWorkflows::FREE_AUDIT` or `LifecycleWorkflows::INBOUND_AUDIT` with status `published` is set to `draft`, and every `WorkflowEnrollment` of those workflows with status `active` or `waiting` is set to `removed` with `current_node_id` and `waiting_for` null. Nothing is deleted. `down()` is a no-op. Running it twice changes nothing.
- Decision for review: `INBOUND_AUDIT` is drafted too, because it is also a free-audit flow and the facts file records the free audit as removed. The seeder only ever creates it as a draft, so this only matters if someone published it by hand.

- [ ] **Step 0: Set up the worktree** (once, before Task 1)

```bash
git -C /c/Users/taylo/top-shelf-crm fetch origin
git -C /c/Users/taylo/top-shelf-crm worktree add -b feat/site-four-products-crm /c/Users/taylo/top-shelf-crm-siteprereq origin/main
cp /c/Users/taylo/top-shelf-crm/.env /c/Users/taylo/top-shelf-crm-siteprereq/.env   # local-only config, never committed
cd /c/Users/taylo/top-shelf-crm-siteprereq && composer install && php artisan test --filter=WebsiteLead
```

Expected: the existing WebsiteLead tests pass on a clean `origin/main`. If any fail before you change anything, note them as pre-existing and continue.

- [ ] **Step 1: Write the failing tests** in `tests/Feature/FreeAuditRetiredTest.php` (class style, `RefreshDatabase`, `Mail::fake()`; do not fake the queue, so the workflow engine actually runs; reuse the house-location setup from `OwnerConfirmedSendTest`)

```php
public function test_run_no_longer_creates_the_free_audit_workflow(): void
{
    $house = $this->house();               // creates is_house location, calls LifecycleWorkflows::run()
    $this->assertFalse(Workflow::withoutGlobalScopes()
        ->where('location_id', $house->id)->where('name', LifecycleWorkflows::FREE_AUDIT)->exists());
}

public function test_a_contact_form_lead_starts_no_audit(): void
{
    $house = $this->house();
    $this->postJson('/api/website-lead', ['name' => 'Pat Lee', 'phone' => '9405550100',
        'source' => 'website-form', 'interests' => ['crm']])->assertOk();
    $this->assertSame(0, WorkflowEnrollment::count());
    $this->assertSame(0, OutboxMessage::count());   // the owner-confirmed outbox used by request_audit
}

public function test_migration_retires_a_live_free_audit_workflow(): void
{
    $house = $this->house();
    $wf = Workflow::withoutGlobalScopes()->create(['location_id' => $house->id,
        'name' => LifecycleWorkflows::FREE_AUDIT, 'status' => 'published', 'trigger' => 'form.submitted', 'graph' => [...]]);
    $live = WorkflowEnrollment::create([... 'workflow_id' => $wf->id, 'status' => 'waiting', 'current_node_id' => 'wait']);
    $done = WorkflowEnrollment::create([... 'workflow_id' => $wf->id, 'status' => 'completed']);
    $other = Workflow::withoutGlobalScopes()->create([... 'location_id' => $customer->id, 'name' => LifecycleWorkflows::FREE_AUDIT, 'status' => 'published']);

    $this->runRetireMigration();            // (require the migration file)->up()
    $this->runRetireMigration();            // idempotent

    $this->assertSame('draft', $wf->fresh()->status);
    $this->assertSame('removed', $live->fresh()->status);
    $this->assertNull($live->fresh()->current_node_id);
    $this->assertSame('completed', $done->fresh()->status);
    $this->assertSame('published', $other->fresh()->status);   // non-house accounts untouched
    $this->assertSame(1, Workflow::withoutGlobalScopes()->where('name', LifecycleWorkflows::FREE_AUDIT)
        ->where('location_id', $house->id)->count());           // nothing deleted
}
```

Use the real model and column names from `app/Models/Workflow.php`, `WorkflowEnrollment.php` and whatever model backs the owner-confirmed outbox (grep `request_audit` in `app/` to find it); the shapes above are the assertions, not the exact constructors.

- [ ] **Step 2: Run** `php artisan test --filter=FreeAuditRetiredTest`. Expected: FAIL (run() still creates the workflow; the migration file does not exist).
- [ ] **Step 3: Implement**: delete the `self::freeAuditFlow($house->id);` call and the `freeAuditFlow()` method; write the migration using `Workflow::withoutGlobalScopes()` and `WorkflowEnrollment` queries scoped to house locations exactly as `haltLiveRuns()` scopes them. Update the two controller comments that say leads land "where the free-audit workflow lives" and "the free-audit flow's request_audit" so they stay true.
- [ ] **Step 4: Fix `OwnerConfirmedSendTest`.** Its `house()` helper relied on `run()` creating the free-audit flow. The owner-confirmed outbox behaviour of `request_audit` is still a live feature (prospect outreach uses it), so: in that test's setup, create its own published `form.submitted` workflow whose graph is trigger → `request_audit` (the minimum the outbox tests need, written inline in the test). Delete the tests that only asserted the FREE_AUDIT graph's shape or the "ask for the listing" SMS branch; keep `haltLiveRuns` coverage by creating the FREE_AUDIT workflow inline. Do not change `InboundAuditFunnelTest` or `OnboardingWorkflowsSeederTest` unless they fail; if they do, report why before editing.
- [ ] **Step 5: Run** `php artisan test --filter="FreeAuditRetiredTest|OwnerConfirmedSendTest|InboundAuditFunnelTest|OnboardingWorkflowsSeederTest|WebsiteLead"`. Expected: PASS.
- [ ] **Step 6: Pint, commit, push** `fix(leads): stop the free-audit workflow on website leads and retire the live copy`.

### Task 2: Lead alert names only "contact form" or "website chat"

**Files:** Modify `app/Http/Controllers/PublicWebsiteLeadController.php` (`leadKind`), `tests/Feature/WebsiteLeadIntakeTest.php` (`test_lead_kind_names_the_tool_that_was_used`).

**Interfaces:** `public static function leadKind(array $lead): string` returns `'website chat'` when `source` is `website-chat` (or missing), else `'contact form'`. The `gbp`/`city`/`page contains audit or gap` branch and the `'Gap Finder (free audit)'` label are removed. `WebsiteLeadMail` keeps calling it for its subject.

- [ ] **Step 1: Change the test first**

```php
public function test_lead_kind_names_the_tool_that_was_used(): void
{
    $this->assertSame('website chat', PublicWebsiteLeadController::leadKind(['source' => 'website-chat']));
    $this->assertSame('website chat', PublicWebsiteLeadController::leadKind([]));
    $this->assertSame('contact form', PublicWebsiteLeadController::leadKind(['source' => 'website-form']));
    $this->assertSame('contact form', PublicWebsiteLeadController::leadKind(
        ['source' => 'website-form', 'gbp' => 'https://g.page/x', 'page' => '/gap-finder-demo.html']));
}
```

- [ ] **Step 2: Run** `php artisan test --filter=WebsiteLeadIntakeTest`. Expected: FAIL on the last assertion.
- [ ] **Step 3: Implement** the two-way `leadKind`. Leave the audit-reply tests in `WebsiteLeadIntakeTest` alone (they cover `RequestAuditAction`, not this label).
- [ ] **Step 4: Run, PASS. Pint, commit, push** `fix(leads): alert says contact form or website chat, no Gap Finder label`.

### Task 3: Website lead keeps product interests and spend-quiz answers

**Files:** Modify `app/Http/Controllers/PublicWebsiteLeadController.php`, `resources/views/emails/website-lead.blade.php`. Test: `tests/Feature/WebsiteLeadTest.php` (add methods).

**Interfaces:**
- `store()` validation adds:
  - `'interests' => ['nullable', 'array', 'max:4']`, `'interests.*' => ['string', 'distinct', 'in:crm,website,phone,ledgerpro']`
  - `'spend' => ['nullable', 'array']`, `'spend.crm' | 'spend.website' | 'spend.phone' | 'spend.accounting' => ['nullable', 'numeric', 'min:0', 'max:100000']`; other `spend` keys are dropped (only these four are read).
- `capture()`: adds tag `interest:<x>` for each interest; the FormSubmission payload gains `interests` (array) and `spend` (array of the four keys, nulls removed) when present. The chat path (`PublicWebsiteChatController`) passes neither and is unchanged.
- New `public static function alertText(array $lead): string`: the body `textCompanyLine()` sends, built as `"New {leadKind}: {name}"` + `" ({business})"` when set + `", {industry}"` when set, then lines for phone, `"Wants: crm, phone"` when interests exist, `"Pays now: CRM $120, phone $80"` when spend exists (whole dollars, keys in the order crm, website, phone, accounting, labelled CRM / website / phone / accounting), `"Google: {gbp}"` only when `gbp` is set, and `need`. No em dash (today's body has one after the business).
- Email view: an "Interested in" row and a "Spends now" row when present; the Google Business Profile row only when `gbp` is filled. The "Came from" row keeps its two values.
- The source whitelist stays `website-form` / `website-chat`. The new site's form sends `website-form`. (Finding: the current live form sends `try-crm`, which the whitelist silently stores as `website-chat`; this plan does not widen the whitelist because the new site fixes the sender.)

- [ ] **Step 1: Failing tests** in `WebsiteLeadTest` (same style as its existing tests: `Mail::fake()`, `config(['website_lead.notify_email' => ...])`, `postJson('/api/website-lead', ...)`)

```php
public function test_saves_interests_and_spend(): void
{
    $this->postJson('/api/website-lead', ['name' => 'Pat Lee', 'phone' => '9405550100', 'source' => 'website-form',
        'interests' => ['crm', 'phone'], 'spend' => ['crm' => 120, 'phone' => '80', 'junk' => 5]])->assertOk();
    $c = Contact::withoutGlobalScopes()->first();
    $this->assertEqualsCanonicalizing(['website-form', 'interest:crm', 'interest:phone'], $c->tags->pluck('name')->all());
    $p = FormSubmission::withoutGlobalScopes()->first()->payload;
    $this->assertSame(['crm', 'phone'], $p['interests']);
    $this->assertEquals(['crm' => 120, 'phone' => 80], $p['spend']);
}

public function test_rejects_bad_interests_and_spend(): void
{
    $base = ['name' => 'Pat', 'phone' => '1', 'source' => 'website-form'];
    foreach ([['interests' => ['crm', 'seo']], ['interests' => 'crm'], ['interests' => ['crm', 'crm']],
              ['interests' => ['crm', 'website', 'phone', 'ledgerpro', 'crm']],
              ['spend' => ['crm' => -1]], ['spend' => ['crm' => 'abc']], ['spend' => ['phone' => 200000]]] as $bad) {
        $this->postJson('/api/website-lead', $base + $bad)->assertStatus(422);
    }
    $this->assertSame(0, Contact::withoutGlobalScopes()->count());
}

public function test_a_lead_without_the_new_fields_still_works(): void
{
    $this->postJson('/api/website-lead', ['name' => 'Pat', 'email' => 'p@example.com'])->assertOk();
    $p = FormSubmission::withoutGlobalScopes()->first()->payload;
    $this->assertArrayNotHasKey('interests', $p);
    $this->assertArrayNotHasKey('spend', $p);
}

public function test_alert_text_lists_what_they_want(): void
{
    $t = PublicWebsiteLeadController::alertText(['name' => 'Pat Lee', 'business' => 'Pat Co', 'industry' => 'vet',
        'phone' => '9405550100', 'source' => 'website-form', 'interests' => ['website', 'phone'],
        'spend' => ['crm' => 120, 'phone' => 80], 'need' => 'Users: 1-10']);
    $this->assertStringStartsWith('New contact form: Pat Lee (Pat Co), vet', $t);
    $this->assertStringContainsString('Wants: website, phone', $t);
    $this->assertStringContainsString('Pays now: CRM $120, phone $80', $t);
    $this->assertStringNotContainsString('Google:', $t);
    $this->assertStringNotContainsString("\u{2014}", $t);
}

public function test_email_shows_interests_and_spend(): void
{
    $this->postJson('/api/website-lead', [... interests + spend ...])->assertOk();
    Mail::assertQueued(WebsiteLeadMail::class, function ($m) {
        $html = $m->render();
        return str_contains($html, 'Interested in') && str_contains($html, 'Spends now')
            && ! str_contains($html, 'Google Business Profile');
    });
}
```

- [ ] **Step 2: Run** `php artisan test --filter=WebsiteLeadTest`. Expected: FAIL.
- [ ] **Step 3: Implement** the validation, tags, payload, `alertText()` (and make `textCompanyLine()` send `self::alertText($data)`), and the email rows.
- [ ] **Step 4: Run** `php artisan test --filter="WebsiteLead|WebsiteChatTest"`. Expected: PASS (the chat path untouched).
- [ ] **Step 5: Pint, commit, push** `feat(leads): website lead keeps product interests and spend-quiz answers`.

### Task 4: AI receptionist and website chat describe the four products

**Files:** Modify `app/Support/AiReceptionist.php` (`notes()`, the `voiceInstructions()` and `chatInstructions()` bases, the class docblock). Test: `tests/Feature/AiReceptionistFlowTest.php` (extend `test_the_words_follow_the_owner_decisions`, add two methods).

**Interfaces:** Method names and signatures unchanged; `PublicWebsiteChatController` and `TelnyxVoiceWebhookController::ensureAssistant` keep calling them. Because `ensureAssistant` fingerprints the voice instructions and greeting, the Telnyx assistant is re-created on the first call after deploy (expected; name it in the handoff).

Content of `notes()` (facts file only; write the final wording at build time, then run the humanizer pass on it):
- What Top Shelf sells: the Top Shelf CRM; websites (sold on their own or with the CRM; the customer owns the site and pays its upkeep directly; Top Shelf sets it up); Top Shelf Phone (a business line inside the CRM, one line covers a team with extensions, only with the CRM); LedgerPro (bookkeeping, added to the CRM only, not tax advice, no QuickBooks sync).
- AI phone answering comes with a Top Shelf Phone line. AI booking also works from the AI chat on a customer's website.
- The AI says it is an AI. Setup and moving the customer list are free. No contract, 30 days' notice, free export.
- Q&A pairs: "What do you do?", "Do you do websites only?", "Can the AI answer my phones?" (yes, with a Top Shelf Phone line), "Can it put callers through to me?" (callers reach a person only by picking an extension on the keypad; the AI takes a message otherwise), "Where are you based?" (DFW, Texas), hours (keep the existing "we work by appointment" answer).
- Removed: local SEO, Google Business Profile, "get found online", every free-audit line and the "Is the audit really free?" pair.

Bases:
- Voice: drop "whether the audit is free" from the simple-facts list and "website, Google listing, or marketing" from the do-not-diagnose line (replace with "their business"). **Taylor 2026-12-07: "Yes, quote prices"** (replaces the 2026-10-08 no-price rule): the voice and chat AI may state the published prices, word for word from this list and nothing else: CRM $99/mo for 1 to 10 users, $199/mo for 11 to 25, 26+ users or multi-location call for pricing; Top Shelf Phone $99/mo per line (one number with several extensions included; another number is another $99), only with the CRM; LedgerPro $50/mo, only with the CRM; website $499 one time, with or without the CRM, the customer owns it and pays its upkeep. No other figures, no discounts, no totals beyond simple addition of these, no price ranges. Keep "never promise results", the capture order and the appointment rule. Add a test that `voiceInstructions()` and `chatInstructions()` contain "$99", "$199", "$50" and "$499" and no longer contain "Never quote a price".
- Chat: "When the visitor wants help, a free audit, or a call back" becomes "wants a demo or a call back"; drop "Do not diagnose their website or Google listing in chat"; for price questions give the published prices above, point to topshelfsolutions.io/pricing for the details, and offer the call.

- [ ] **Step 1: Failing tests**

```php
public function test_notes_describe_only_the_four_products(): void
{
    $all = AiReceptionist::notes().AiReceptionist::voiceInstructions().AiReceptionist::chatInstructions().AiReceptionist::greeting();
    foreach (['Top Shelf CRM', 'Top Shelf Phone', 'LedgerPro', 'website', 'extension', 'keypad', 'tax advice', 'QuickBooks'] as $must) {
        $this->assertStringContainsStringIgnoringCase($must, AiReceptionist::notes(), $must);
    }
    foreach (['audit', 'SEO', 'Google Business Profile', 'get found', 'Signature', 'leak', '$50 a month per line',
              'transfer you', 'put you through to', "\u{2013}"] as $banned) {
        $this->assertStringNotContainsStringIgnoringCase($banned, $all, $banned);
    }
    foreach (preg_split('/(?<=[.?!])\s+/', AiReceptionist::notes()) as $s) {
        if (preg_match('/AI (phone|call) answering|AI answers (your )?(phone|calls)/i', $s)) {
            $this->assertMatchesRegularExpression('/phone line|Top Shelf Phone/i', $s, $s);
        }
    }
}

public function test_voice_and_chat_share_the_notes(): void
{
    $this->assertStringContainsString(AiReceptionist::notes(), AiReceptionist::voiceInstructions());
    $this->assertStringContainsString(AiReceptionist::notes(), AiReceptionist::chatInstructions());
    $this->assertStringContainsString('pricing', AiReceptionist::chatInstructions());
}
```

- [ ] **Step 2: Run** `php artisan test --filter=AiReceptionistFlowTest`. Expected: FAIL (audit, SEO present).
- [ ] **Step 3: Rewrite** `notes()` and the two bases as above, then run the `humanizer` skill on the new prose (voice sample: the existing greeting and Q&A lines; it must not add facts). Check every claim against the facts file `_note` entries dated 2026-11-30, 2026-12-06 and 2026-12-07.
- [ ] **Step 4: Run** `php artisan test --filter="AiReceptionistFlowTest|WebsiteChatTest"`. Expected: PASS (the existing fingerprint test at line ~126 still compares against `voiceInstructions()` and passes unchanged).
- [ ] **Step 5: Pint, commit, push** `feat(ai): receptionist and website chat describe the four products, no audit or SEO`.

### Task 5: Booking form records SMS consent

Not listed in spec section 8a, but spec goal 5 needs it: the site's booking form asks for a phone number, so it must carry SMS consent like the Contact form.

**Files:** Modify `app/Http/Controllers/Api/PublicBookingController.php` (`book()`). Create `tests/Feature/PublicBookingConsentTest.php` (copy the slot setup from `DealerRoleWriteGatesTest`'s booking test, lines ~220-235).

**Interfaces:** `book()` validation adds `'sms_consent' => ['nullable', 'boolean']`; when truthy, the found-or-created contact gets the `sms-consent` tag in the calendar's location (same `Tag::withoutGlobalScopes()->firstOrCreate` + `syncWithoutDetaching` pattern as `PublicWebsiteLeadController`). Absent or false changes nothing. The response is unchanged.

- [ ] **Step 1: Failing tests**

```php
public function test_booking_with_consent_tags_the_contact(): void
{
    $slot = $this->openSlot();
    $this->postJson('/api/booking', ['first_name' => 'Pat', 'phone' => '9405550100', 'slot' => $slot, 'sms_consent' => true])->assertOk();
    $this->assertContains('sms-consent', Contact::withoutGlobalScopes()->first()->tags->pluck('name')->all());
}

public function test_booking_without_consent_adds_no_tag(): void
{
    $slot = $this->openSlot();
    $this->postJson('/api/booking', ['first_name' => 'Pat', 'email' => 'p@example.com', 'slot' => $slot])->assertOk();
    $this->assertNotContains('sms-consent', Contact::withoutGlobalScopes()->first()->tags->pluck('name')->all());
}
```

- [ ] **Step 2: Run** `php artisan test --filter=PublicBookingConsentTest`. Expected: FAIL.
- [ ] **Step 3: Implement.** **Step 4: Run, PASS.**
- [ ] **Step 5: Pint, commit, push** `feat(booking): public booking records SMS consent`.

### Task 6: Full suite, ready for Taylor's go

- [ ] **Step 1:** `php artisan test`. Expected: all pass, or only the failures you recorded as pre-existing in Task 1 Step 0.
- [ ] **Step 2:** `vendor/bin/pint --test`. Expected: clean.
- [ ] **Step 3:** `git fetch origin && git log --oneline origin/main..HEAD` and `git diff --stat origin/main...HEAD`: only the files named in this plan changed. If `origin/main` moved, rebase this branch onto it (never onto another session's branch) and rerun Step 1.
- [ ] **Step 4:** Push and report to the Manager (who runs the Judge): branch `feat/site-four-products-crm`, last SHA, test count, and for Taylor: (1) the migration drafts the house free-audit workflow and removes its live runs, nothing deleted; (2) callers will hear the new receptionist notes and the Telnyx assistant re-creates on the first call after deploy; (3) the AI still never quotes prices (owner rule 2026-10-08) and now points chat visitors to the pricing page, so he may want to lift that rule; (4) deploy this before the site. Do not merge or deploy.
