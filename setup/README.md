# Setup guide

About 5 minutes. You need a ChatGPT account that can read images and browse the web.

## Step 1. Download the files
On the repo's GitHub page, click the green **Code** button, then **Download ZIP**, and unzip it. If you use git: `git clone` the repo.

## Step 2. Create a Project
In ChatGPT's sidebar, click **Projects**, then **New project**. Call it "Post to Pipeline". A Project keeps the instructions and files together, so every chat in it works the same way.

## Step 3. Add the instructions
Open the Project, click the three dots, and choose **Project settings**. Open [`project-instructions.md`](project-instructions.md), copy everything between the two lines, and paste it into **Instructions**. Save.

## Step 4. Upload 2 files
In the Project, add these files from the `knowledge` folder:
- `run-this-post.md`: the method and the 5 kinds of post
- `frontal-playbook.md`: the GTM rules ChatGPT uses to judge a play

## Step 5. Your company (optional)
Without anything else, ChatGPT asks for your website, reads it and shows a short snapshot for you to correct. To skip that and get sharper answers, fill in [`knowledge/my-company.md`](../knowledge/my-company.md) and upload it too. Delete the hints in square brackets, and leave out anything you would not show a new hire.

## Step 6. Check it works
In the Project, say **"What can you do?"**. ChatGPT should say it turns a post, ad, landing page, playbook or cold email into a campaign, content and a plan. Then share any LinkedIn post you saved and say **"Run this post. My website is [your link]."** It should show your company snapshot first.

## Troubleshooting

**It did not ask for my website or use my company.** Check you are chatting inside the Project, not in a normal chat, and that `run-this-post.md` is uploaded.

**The snapshot is wrong.** Correct it in one message, such as "We sell to CFOs, not founders." It uses your correction for the rest of the chat. For good, fill in `my-company.md`.

**It cannot read the screenshot.** Share a larger screenshot, split a long page into several, or paste the text.

**It cannot open a link.** Some sites block automated reading. Share a screenshot or paste the text.

**It copied words from the original.** Say "Keep the structure but change every word, as the method says."

**It treated their results as mine.** Say "Mark their numbers as their claim." The method requires it.

**I changed the method or a kind.** Run `python tools/build.py` and upload the new `knowledge/run-this-post.md` in place of the old one.
