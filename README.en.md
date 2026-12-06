# reclamation-vol: claim after a cancelled or delayed flight (Canada, Quebec)

> [!CAUTION]
> ## Use at your own risk
> ### This is not legal advice. No warranty. No liability on the author's part.
>
> Nor is it professional advice of any kind. It is an unofficial general
> information tool that relies on artificial intelligence, and AI can be
> wrong or out of date. Check every amount, deadline and rule against the
> official source before you act. **You alone are responsible** for your
> claim, for what you send and for your deadlines.
>
> ### By using this skill or the information in this repository, you accept all the terms of use and the disclaimer of liability ([disclaimer](AVERTISSEMENT.md) and [license](LICENSE)).
>
> ### [Read the full disclaimer](AVERTISSEMENT.md) before using it.

**[Version française](README.md)** (the skill was written in French first)

**Version 1.1.0** · Rules checked on December 5, 2026 · MIT License

A skill for Claude that helps a passenger get what they are owed when a
flight goes wrong: rebooking, refund, compensation, expenses. It covers the
moment it happens, at the counter at 5 a.m., and what comes after: evidence
file, calculation, claim letter, filing, recourse.

The skill answers in the user's language. Its reference files are in French.

## What it does

| Command | When to use it |
|---|---|
| `/reclamation-vol urgence` | Your flight was just cancelled: what to demand, what **not** to click, what to say at the counter |
| `/reclamation-vol dossier` | Build the evidence file: documents, call log, aircraft check |
| `/reclamation-vol calcul` | How much to claim: certain, likely, arguable, without being paid twice |
| `/reclamation-vol lettre` | Write the claim letter (French or English) |
| `/reclamation-vol deposer` | File step by step, with the checklist to prepare first |
| `/reclamation-vol suivi` | After the airline's answer, or 30 days of silence: CTA, small claims, chargeback, insurance |
| `/reclamation-vol veille` | Re-check the rules before acting |
| `/reclamation-vol help` | List of commands |

## It checks what changed, every time

Air passenger rules move: a federal bill (C-31) is under study, and amendments
to the regulations (APPR) have been proposed. The skill keeps a list of every
fact that may change, with its last verification date
([`reference/faits-dates.md`](reclamation-vol/reference/faits-dates.md)), and
tells you **first** if something changed since.

## Installation

**1. Download the skill** (one file, no GitHub account needed):
[**reclamation-vol.zip**](../../releases/latest/download/reclamation-vol.zip).
Do not unzip it. By downloading it, you agree to use it at your own risk
(see the [disclaimer](AVERTISSEMENT.md)).

**2. Add it to Claude** (Free, Pro, Max, Team and Enterprise plans; code
execution must be enabled):

1. Open Claude, then **Customize > Skills**.
2. Click **+**, then **Create skill**, then **Upload a skill**.
3. Pick the `reclamation-vol.zip` file.
4. Check that the skill is turned on in the list.

Then just tell Claude: "My flight was cancelled, help me" or
`/reclamation-vol help`.

On Team or Enterprise plans, an admin must have enabled skills. Menus can
change: if in doubt, see the official help page "Use skills in Claude"
(support.claude.com).

**Claude Code**: copy the `reclamation-vol/` folder into `~/.claude/skills/`.

Before installing any skill you find online, read its `SKILL.md`: it is
plain text, and you should know what it asks Claude to do. Only download
this skill from this page.

## No special tools needed

No browser extension or email access required. You do the clicking, and
Claude tells you where to go and what to answer, screen by screen, based on
flows observed on real claims. If a screen has changed, send it a
screenshot.

## It cites its sources, and you check them

Every amount, deadline or rule comes with its source (regulation section, CTA
decision, court ruling, official page) and the date it was checked. Every
calculation, letter or plan ends with a "Check this yourself" block. The first
answer of every conversation starts with the disclaimer: not legal advice, no
warranty, no liability on the author's part, use at your own risk. AI can be
wrong or out of date: check the source before you act. You remain responsible
for your claim.

## What it does not do

- It never files, sends, pays or cancels anything for you: it prepares, you
  click.
- It does not replace a lawyer.
- **Scope**: flights to, from or within Canada; Quebec remedies. Step-by-step
  filing was only observed with Air Canada. Outside Quebec, small claims are
  provincial. EU 261 and US rules are not covered.

## Your data

- **Never post your booking reference together with your last name**: together
  they give access to your booking.
- **A claim chatbot can file without the final click.** It happened while this
  skill was being built. Only open an airline's claim form to file for real,
  once everything is ready, then check your email.
- **Tick every passenger in your very first request.** At Air Canada, the
  chatbot can't add passengers afterwards: you have to wait for the agent's
  email and reply to it.

## A rule changed? Found a mistake?

Open an [issue](../../issues/new/choose).

## No affiliation

Not affiliated with Air Canada, any airline, the Canadian Transportation
Agency, Transport Canada, the courts or any financial institution.

## License

[MIT](LICENSE). Provided "as is", without warranty. See also the
[disclaimer](AVERTISSEMENT.md).
