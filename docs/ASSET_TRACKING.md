# MORIA ASSET TRACKING SYSTEM

Track all generated assets, prompts used, and performance data.

---

## MASTER REFERENCE IMAGES

### Reference Set Checklist

**HEADSHOTS (5 needed):**
- [ ] Front view, neutral expression
- [ ] 3/4 left view, slight smile
- [ ] 3/4 right view, neutral
- [ ] Profile view (side)
- [ ] Looking up, engaged expression

**FULL BODY (5 needed):**
- [ ] Standing straight, front
- [ ] Walking pose
- [ ] Sitting at desk
- [ ] Casual lean/relaxed
- [ ] Statement pose (confident)

**OUTFITS (5 needed):**
- [ ] Work mode (graphic tee + cargo pants + boots)
- [ ] Elevated casual (black top + statement pants)
- [ ] Cozy/reading (flannel + comfortable)
- [ ] Statement/fashion (cyberpunk inspired)
- [ ] Casual lifestyle (hoodie + jeans)

**LOCATIONS (5 needed):**
- [ ] Home office/desk setup
- [ ] Coffee shop/café
- [ ] Urban outdoor/street
- [ ] Studio/neutral background
- [ ] Personal space/cozy

**EMOTIONS (5 needed):**
- [ ] Neutral/resting
- [ ] Excited/enthusiastic
- [ ] Frustrated/challenged
- [ ] Thoughtful/contemplative
- [ ] Laughing/genuine joy

**Total needed: 25 master reference images**

---

## IMAGE GENERATION LOG

Use this format to track each image generation:

```
IMAGE ID: moria_[type]_[context]_[date]_v[number]
DATE: [YYYY-MM-DD]
TOOL: [Midjourney / Nano Banana Pro / Seedream]
PROMPT: [Full prompt used]
SETTINGS: [Any specific settings, model version, aspect ratio]
SEED: [If applicable]
QUALITY: [1-5 rating]
USED IN: [Which post/video]
NOTES: [What worked/didn't work]
```

### Example Entry:

```
IMAGE ID: moria_headshot_office_20260128_v1
DATE: 2026-01-28
TOOL: Midjourney v6.1
PROMPT: portrait of a 23 year old woman with platinum blonde shoulder-length bob hair, light blue eyes, fair skin with freckles, wearing black graphic tee, home office with dual monitors, warm lighting, focused expression --ar 9:16 --style raw --v 6.1
SETTINGS: --ar 9:16 --style raw --v 6.1
SEED: 1234567
QUALITY: 5/5 (Perfect consistency)
USED IN: Day 2 - The Manifesto
NOTES: Face extremely consistent, freckles visible, good lighting. Use this as reference for future office shots.
```

---

## VIDEO GENERATION LOG

```
VIDEO ID: moria_[content]_[date]_v[number]
DATE: [YYYY-MM-DD]
SOURCE IMAGE: [Image ID used]
TOOL: [Veo 3.1 / Kling]
PROMPT: [Full video prompt]
DURATION: [seconds]
QUALITY: [1-5 rating]
USED IN: [Which post]
RENDER TIME: [minutes]
ISSUES: [Any problems encountered]
NOTES: [What worked well]
```

### Example Entry:

```
VIDEO ID: moria_office_work_20260128_v1
DATE: 2026-01-28
SOURCE IMAGE: moria_headshot_office_20260128_v1
TOOL: Veo 3.1
PROMPT: Young woman working at computer desk, typing naturally, occasional glances at screen, camera slow pan right, 8 seconds, professional lighting
DURATION: 8 seconds
QUALITY: 4/5 (Minor hand artifact)
USED IN: Day 2 - The Manifesto
RENDER TIME: 3 minutes
ISSUES: Right hand slightly warped when typing - kept shot wide to minimize
NOTES: Camera movement smooth, facial expressions natural. Next time keep hands less prominent or use different angle.
```

---

## AUDIO GENERATION LOG

```
AUDIO ID: moria_vo_[brief]_[date]
DATE: [YYYY-MM-DD]
TOOL: ElevenLabs
VOICE MODEL: [Model name/ID]
SCRIPT: [Full script text]
DURATION: [seconds]
TONE DIRECTION: [Given to tool]
QUALITY: [1-5 rating]
USED IN: [Which post]
NOTES: [Observations]
```

### Example Entry:

```
AUDIO ID: moria_vo_tool_review_20260128
DATE: 2026-01-28
TOOL: ElevenLabs
VOICE MODEL: [Your custom Moria voice]
SCRIPT: "I tested Runway ML's new feature for 3 hours. Here's what actually worked..."
DURATION: 45 seconds
TONE DIRECTION: Conversational, enthusiastic but honest, emphasis on "actually"
QUALITY: 5/5
USED IN: Day 3 - First Tool Test
NOTES: Perfect pacing, natural emphasis. This voice setting is the keeper.
```

---

## POST PERFORMANCE TRACKING

```
POST DATE: [YYYY-MM-DD]
DAY #: [1-30]
TITLE: [Content brief]
CONTENT PILLAR: [Tool Review / Learning / News / Personal / Meta]
FORMAT: [Text overlay / Voiceover]
DURATION: [seconds]
POSTED TIME: [HH:MM AM/PM]

ASSETS USED:
- Image: [ID]
- Video: [ID]
- Audio: [ID if applicable]

CAPTION: [First line / hook]
HASHTAGS: [List]
MUSIC: [Track name/trending sound]

PERFORMANCE (24 HOURS):
- Views: [number]
- Likes: [number]
- Comments: [number]
- Shares: [number]
- Saves: [number]
- Engagement Rate: [%]

PERFORMANCE (7 DAYS):
- Views: [number]
- Engagement Rate: [%]

TOP COMMENTS:
- [Notable comment 1]
- [Notable comment 2]

LEARNINGS:
- What worked:
- What didn't:
- Do again:
- Avoid:
```

---

## WEEKLY SUMMARY TEMPLATE

```
WEEK #: [1-4]
DATES: [Start - End]

POSTS THIS WEEK: [#]
CONTENT MIX:
- Tool Reviews: [#]
- Learning Journey: [#]
- Industry News: [#]
- Personal: [#]
- Meta: [#]

TOP PERFORMING POST:
- Title: [Brief]
- Views: [#]
- Engagement: [%]
- Why it worked: [Analysis]

LOWEST PERFORMING POST:
- Title: [Brief]
- Views: [#]
- Engagement: [%]
- Why it didn't work: [Analysis]

FOLLOWER GROWTH:
- Start of week: [#]
- End of week: [#]
- Net growth: [+#]
- Growth rate: [%]

AVERAGE STATS:
- Avg views per post: [#]
- Avg engagement rate: [%]
- Avg watch time: [% / seconds]

KEY LEARNINGS:
1. [Insight about content]
2. [Insight about timing]
3. [Insight about format]

ADJUSTMENTS FOR NEXT WEEK:
1. [Change to make]
2. [Thing to try]
3. [Thing to stop doing]

PRODUCTION TIME:
- Total hours spent: [#]
- Avg time per post: [minutes]
- Most time-consuming: [Task]
- Could optimize: [Area]
```

---

## TOOL PERFORMANCE TRACKING

Track which tools give best results:

### IMAGE GENERATION

**Midjourney:**
- Consistency: [1-5]
- Quality: [1-5]
- Speed: [1-5]
- Cost: [$]
- Best for: [Use case]
- Avoid for: [What doesn't work]

**Nano Banana Pro:**
- Consistency: [1-5]
- Quality: [1-5]
- Speed: [1-5]
- Cost: [$]
- Best for: [Use case]
- Avoid for: [What doesn't work]

**Seedream 4.5:**
- Consistency: [1-5]
- Quality: [1-5]
- Speed: [1-5]
- Cost: [$]
- Best for: [Use case]
- Avoid for: [What doesn't work]

### VIDEO GENERATION

**Veo 3.1:**
- Consistency: [1-5]
- Motion quality: [1-5]
- Speed: [1-5]
- Cost: [$]
- Best for: [Type of movement]
- Avoid for: [What doesn't work]

**Kling:**
- Consistency: [1-5]
- Motion quality: [1-5]
- Speed: [1-5]
- Cost: [$]
- Best for: [Type of movement]
- Avoid for: [What doesn't work]

---

## PROMPT SUCCESS TRACKING

### PROMPTS THAT WORK CONSISTENTLY

**Image prompts:**
1. [Brief description] → [Prompt snippet] → Success rate: [%]
2. [Brief description] → [Prompt snippet] → Success rate: [%]

**Video prompts:**
1. [Brief description] → [Prompt snippet] → Success rate: [%]
2. [Brief description] → [Prompt snippet] → Success rate: [%]

### PROMPTS TO AVOID

**Doesn't work:**
1. [Prompt that failed] → Why: [Reason]
2. [Prompt that failed] → Why: [Reason]

---

## CONSISTENCY ISSUES LOG

Track when Moria doesn't look like Moria:

```
DATE: [YYYY-MM-DD]
ISSUE: [Description - wrong hair, age, face, etc.]
TOOL: [Which tool]
PROMPT: [What was used]
POTENTIAL CAUSE: [Why it went wrong]
SOLUTION: [How to fix/avoid]
```

---

## TIME TRACKING

Track actual time spent vs. estimates:

### BATCH PRODUCTION SESSION

**Date:** [YYYY-MM-DD]
**Posts created:** [#]

**Time breakdown:**
- Script writing: [minutes]
- Image generation: [minutes]
- Video generation: [minutes]
- Audio generation: [minutes]
- Editing: [minutes]
- Exporting: [minutes]
- Caption writing: [minutes]
**Total:** [hours:minutes]

**Per post average:** [minutes]

**Observations:**
- Bottleneck: [What took longest]
- Could speed up: [Opportunity]

---

## NEWSLETTER INTEGRATION TRACKING

Track traffic from TikTok to newsletter:

**Week:** [#]
**Bio link clicks:** [#]
**Newsletter signups from TikTok:** [#]
**Conversion rate:** [%]

**Which posts drove most traffic:**
1. [Post title] → [# clicks]
2. [Post title] → [# clicks]

---

## 30-DAY FINAL REPORT TEMPLATE

```
EXPERIMENT COMPLETE: [Date]

FINAL STATS:
- Total posts: [#]
- Total followers: [#]
- Total views: [#]
- Avg engagement rate: [%]
- Posts over 10K views: [#]

GOALS ACHIEVED:
- [✓/✗] 500+ followers
- [✓/✗] 3-5% engagement rate
- [✓/✗] 2-3 posts hit 10K+ views

CONTENT LEARNINGS:
1. [Major insight]
2. [Major insight]
3. [Major insight]

TECHNICAL LEARNINGS:
1. [Tool/process insight]
2. [Tool/process insight]
3. [Tool/process insight]

BIGGEST SURPRISES:
1. [Unexpected finding]
2. [Unexpected finding]

BIGGEST CHALLENGES:
1. [Challenge faced]
2. [Challenge faced]

TIME INVESTMENT:
- Total hours: [#]
- Worth it? [Yes/No - why]

COST BREAKDOWN:
- Image generation: [$]
- Video generation: [$]
- Audio generation: [$]
- Other tools: [$]
- Total: [$]

NEXT STEPS:
- Continue? [Yes/No]
- If yes, what changes:
- If no, why:

NEWSLETTER CONTENT CREATED:
- [# of articles/posts based on this experiment]
- Subscriber response: [Feedback]

WOULD RECOMMEND TO OTHERS? [Yes/No - why]
```

---

## HOW TO USE THIS SYSTEM

**Daily:**
- Log each asset generated (use templates above)
- Track post performance in real-time

**Weekly:**
- Fill out weekly summary
- Review what's working/not working
- Adjust next week's content plan

**End of 30 days:**
- Complete final report
- Compile learnings for newsletter
- Decide on next steps

---

**TIPS FOR TRACKING:**

✓ **Be honest** - Track failures as much as successes
✓ **Note everything** - Small details matter for consistency
✓ **Review regularly** - Data only helps if you look at it
✓ **Don't overthink** - 5 minutes per day keeps you on track
✓ **Use for newsletter** - This tracking becomes content gold

---

**Save this file → Update as you go → Reference for newsletter content**
