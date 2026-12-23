<p align="center">
  <a href="https://frontal.so">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/frontal-logo-on-dark.svg">
      <img alt="Frontal" src="assets/frontal-logo-on-light.svg" height="40">
    </picture>
  </a>
</p>

<h1 align="center">Post to Pipeline</h1>

<p align="center">
  <b>You have saved hundreds of LinkedIn strategies. How many have you actually run?</b><br>
  Screenshot any GTM play, add your website, and ChatGPT turns it into a campaign, content and a plan for your company. No code. Set up in 5 minutes.
</p>

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#what-you-can-run">What you can run</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-to-use-it">How to use it</a> ·
  <a href="#what-chatgpt-will-never-do">Safety</a> ·
  <a href="#faq">FAQ</a>
</p>

---

## How it works

1. **Screenshot it.** A LinkedIn strategy post, a competitor's ad, a landing page, a sales playbook or a cold email.
2. **Add your website.** ChatGPT reads it and shows you a 6-line snapshot of your company, with links, for you to correct.
3. **Say "Run this post".** ChatGPT takes out the method behind the post, checks if it fits your company, and hands back your pack:
   - **The campaign:** ads, emails, messages or page copy, written for your buyers and ready to use
   - **The content:** LinkedIn posts that go with it, in your voice
   - **The execution plan:** day by day, who does what, and the number that tells you it worked

It keeps the structure of the original and changes every word, so nothing is copied. Their results are marked as their claim, never promised to you.

## What you can run

| You share | You get back |
|---|---|
| [A LinkedIn strategy post](kinds/01-linkedin-strategy.md) | The play rebuilt for your company: first messages, 2 posts, a 7-day plan |
| [A competitor's ad](kinds/02-competitor-ad.md) | What it really says, 3 ads that answer it, a 14-day test plan |
| [A landing page](kinds/03-landing-page.md) | Your page rewritten with the same structure, and the 3 changes to make first |
| [A sales playbook or framework](kinds/04-sales-playbook.md) | Your version for your buyers, a call cheat sheet, and a practice round |
| [A cold email or message](kinds/05-cold-email.md) | Why it works, a 3-version sequence for your list, and a send plan |

Each page has the exact words to say, everything you get back, and what good looks like. The full method ChatGPT follows is in [`method.md`](method.md).

## Quick start

1. **Download.** Click the green **Code** button on this page, then **Download ZIP**, and unzip it.
2. **Create a Project.** In ChatGPT, click **Projects**, then **New project**. Call it "Post to Pipeline".
3. **Add the instructions.** In the Project, click the three dots, then **Project settings**. Paste the text from [`setup/project-instructions.md`](setup/project-instructions.md) into **Instructions**.
4. **Upload 2 files** from the `knowledge` folder: `run-this-post.md` and `frontal-playbook.md`.
5. **Optional:** fill in [`knowledge/my-company.md`](knowledge/my-company.md) and upload it too. ChatGPT then skips the website step and answers are sharper.

Then drop a screenshot into the Project and say: **"Run this post. My website is [your link]."**

The [setup guide](setup/README.md) walks through every step, with fixes for common problems. Prefer one link for your whole team? [Build it as a custom GPT](setup/custom-gpt.md).

## How to use it

- **Share the play:** a screenshot, a link, or pasted text all work. For a long page, share several screenshots or the link.
- **Give your website once per chat.** ChatGPT shows a company snapshot; correct it in one message and it uses it for the rest of the chat.
- **Name the kind if you want:** "This is a competitor's ad" helps when a screenshot could be two things.
- **Ask for more:** "Make the ads shorter", "Write post 2 in full", "Turn the plan into a checklist" or "Practice" (for a sales playbook).
- **Read before you use:** every answer ends with "What to check before you use this". Check those points before anything goes live.

If the play does not fit your company, ChatGPT says so and suggests the closest version that would, instead of forcing it.

## What ChatGPT will never do

- Copy someone else's words. It keeps the structure and changes every word.
- Present their results as yours. Their numbers are marked "(their claim, not checked)".
- Make up proof. Gaps say [add proof here]. Every fact about a real company gets a source link.
- Send, post or publish anything. Everything is a draft for you.
- Log in to LinkedIn or automate it. If a play needs that, it gives you a version you do by hand.

These rules are in the Project instructions, so they apply to every answer.

## What you need

- A ChatGPT account that can read images and browse the web. Projects and making a custom GPT may need a paid plan.
- Your website, or a filled-in `my-company.md`.
- No API keys and no code.

## FAQ

**Do I have to fill in a long form first?** No. Your website is enough. `my-company.md` is optional, for sharper answers.

**Will it copy the post?** No. It keeps the structure and changes every word, and it never uses the original's hooks or examples.

**What if the post is from a much bigger company?** The fit check says what the play depends on, such as a big audience or a budget, and adapts it to your size.

**Can my team use it?** Yes. Build it as a [custom GPT](setup/custom-gpt.md) and share the link. Without `my-company.md`, each person gives their own website, so one GPT works for any company.

**Can I change how it works?** Yes. Edit `method.md` or a file in `kinds/`, run `python tools/build.py`, and upload the new `knowledge/run-this-post.md`.

## What is in this repo

| Path | What it is |
|---|---|
| `method.md` | The step-by-step method ChatGPT follows |
| `kinds/` | One page per kind of post: what to say and what you get |
| `knowledge/` | The files you upload to ChatGPT |
| `setup/` | Setup guide, Project instructions and custom GPT steps |
| `tools/build.py` | Rebuilds `knowledge/run-this-post.md` and checks every file |

---

## Built by Frontal

<p>
  <a href="https://frontal.so">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/frontal-logo-on-dark.svg">
      <img alt="Frontal" src="assets/frontal-logo-on-light.svg" height="28">
    </picture>
  </a>
</p>

[Frontal](https://frontal.so) builds and runs GTM systems for B2B companies. Post to Pipeline uses Frontal's own playbooks, published free. More free plays at [stealthisgtm.com](https://stealthisgtm.com).

Want the right plays run for your team? **[Book 30 minutes with our team](https://book.frontal.so/)**.

<p align="center">MIT licensed. Use it, fork it, change it.</p>
