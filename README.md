# Run This Post

**You have saved hundreds of LinkedIn strategies. How many have you actually run?**

Screenshot any LinkedIn strategy, competitor ad, landing page or sales playbook. Add your website. ChatGPT adapts it to your business and hands back a ready-to-use campaign, the content to go with it, and a day-by-day plan to run it.

By Alex Vacca and [Frontal](https://frontal.so). More free GTM plays at [stealthisgtm.com](https://stealthisgtm.com).

No code. No terminal. Set up in about 5 minutes.

---

## How it works

1. **Screenshot it.** A LinkedIn post, an ad, a landing page, a sales playbook or a cold email.
2. **Add your website.** ChatGPT reads it and shows you a 6-line snapshot of your company to correct.
3. **Say "Run this post".** You get back your pack:
   - **The campaign:** ads, emails, messages or page copy, written for your buyers and ready to use
   - **The content:** LinkedIn posts and pieces that go with it, in your voice
   - **The execution plan:** day by day, who does what, and the number that tells you it worked

## What you can run

| You share | You get back |
|---|---|
| [A LinkedIn strategy post](kinds/01-linkedin-strategy.md) | The play rebuilt for your company: first messages, 2 posts, a 7-day plan |
| [A competitor's ad](kinds/02-competitor-ad.md) | What it really says, 3 ads that answer it, a 14-day test plan |
| [A landing page](kinds/03-landing-page.md) | Your page rewritten with the same structure, and the 3 changes to make first |
| [A sales playbook or framework](kinds/04-sales-playbook.md) | Your version for your buyers, a call cheat sheet, and a practice round |
| [A cold email or message](kinds/05-cold-email.md) | Why it works, a 3-version sequence for your list, and a send plan |

See [a full example answer](examples/example-answer.md).

---

## Set it up (5 minutes)

1. **Get the files.** Click the green **Code** button on this page, then **Download ZIP**, and unzip it. (Or `git clone` this repo.)
2. **Create a Project in ChatGPT.** In the sidebar, click **Projects**, then **New project**, and call it "Run this post".
3. **Paste the instructions.** Open the Project, click the three dots, choose **Project settings**, and paste the text from [`setup/project-instructions.md`](setup/project-instructions.md) into **Instructions**.
4. **Upload 2 files** from the `knowledge` folder to the Project: `run-this-post.md` and `frontal-playbook.md`.
5. **Optional:** fill in [`knowledge/my-company.md`](knowledge/my-company.md) and upload it too. Then ChatGPT skips the website step and answers are sharper.

Now try it: drop a screenshot into the Project and say **"Run this post. My website is [your link]."**

Rather have one link to share with your team? [Build it as a custom GPT](setup/custom-gpt.md).

## Try it with our samples

Five made-up screenshots, one for each kind, are in [`examples`](examples/README.md). Use them with your own website, or with the made-up company in [`examples/sample-company.md`](examples/sample-company.md).

## What ChatGPT will never do

- Copy someone else's words. It keeps the structure and changes every word.
- Present their results as yours. Their numbers are marked "(their claim, not checked)".
- Make up proof. Gaps say [add proof here]. Every fact about a real company gets a source link.
- Send, post or publish anything. Everything is a draft for you.
- Log in to LinkedIn or automate it. If a play needs that, it gives you a version you do by hand.

These rules are in the Project instructions, so they apply to every answer. Still read what it gives you before you use it.

## What you need

- A ChatGPT plan that can read images and browse the web. Making a Project or a custom GPT may need a paid plan; check ChatGPT's plans page.
- Nothing else: no API keys and no code.

---

## Want this built around your company?

The prompts are free. Knowing which plays to run first, and wiring them into your tools, is the hard part. That is what we do at Frontal for 300+ B2B companies.

**[Book 30 minutes with my team](https://book.frontal.so/)**: show us your pipeline, your tools and what you have tried, and we will tell you the first plays we would run for your team.

Alex Vacca, Founder and CEO of Frontal. [X](https://x.com/itsalexvacca) · [LinkedIn](https://www.linkedin.com/in/alex-vacca) · [More free GTM plays](https://stealthisgtm.com)

---

## For contributors

`knowledge/run-this-post.md` is built from [`method.md`](method.md) and the [`kinds`](kinds/) folder. Edit those, then run `python tools/build.py`, which also checks every file.

MIT licensed.
