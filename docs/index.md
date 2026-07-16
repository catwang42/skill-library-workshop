---
hide:
  - navigation
  - toc
---

<section class="skl-hero" markdown="1">
<div class="skl-hero__grid" markdown="1">
<div class="skl-hero__intro" markdown="1">

# Skill Library Field Workshop

<p class="skl-hero__lead">Run your agent skill library like an operator: measure every skill against the task it claims to help with, ship only on evidence, and retire the ones that stop earning their context cost.</p>

<div class="skl-hero__cta" markdown="span">
[Start the workshop](setup.md){ .md-button .md-button--primary }
[Browse modules](modules/01-why-skills.md){ .md-button }
</div>

</div>
<div class="skl-hero__pipe" markdown="1">
<div class="skl-pipeline" markdown="1">
<div class="skl-pipeline__chip" markdown="span"><span class="skl-pipeline__num">01</span><span class="skl-pipeline__ic">:material-lightbulb-on-outline:</span><span>Why skills</span></div>
<div class="skl-pipeline__chip" markdown="span"><span class="skl-pipeline__num">02</span><span class="skl-pipeline__ic">:material-file-tree:</span><span>Skill anatomy</span></div>
<div class="skl-pipeline__chip" markdown="span"><span class="skl-pipeline__num">03</span><span class="skl-pipeline__ic">:material-target:</span><span>Triggering</span></div>
<div class="skl-pipeline__chip" markdown="span"><span class="skl-pipeline__num">04</span><span class="skl-pipeline__ic">:material-bookshelf:</span><span>Library design</span></div>
<div class="skl-pipeline__chip" markdown="span"><span class="skl-pipeline__num">05</span><span class="skl-pipeline__ic">:material-flask-outline:</span><span>Evals &amp; ablation</span></div>
<div class="skl-pipeline__chip" markdown="span"><span class="skl-pipeline__num">06</span><span class="skl-pipeline__ic">:material-shield-check-outline:</span><span>Governance</span></div>
</div>
</div>
</div>
</section>

<div class="skl-stats" markdown="1">
<div class="skl-card skl-stat" markdown="1">
<div class="skl-stat__icon" markdown="span">:material-book-open-variant:</div>
<div class="skl-stat__num">6</div>
<div class="skl-stat__label">Concept modules</div>
</div>
<div class="skl-card skl-stat" markdown="1">
<div class="skl-stat__icon" markdown="span">:material-target:</div>
<div class="skl-stat__num">4</div>
<div class="skl-stat__label">Differentiators</div>
</div>
<div class="skl-card skl-stat" markdown="1">
<div class="skl-stat__icon" markdown="span">:material-toolbox-outline:</div>
<div class="skl-stat__num">3</div>
<div class="skl-stat__label">Reference skills</div>
</div>
<div class="skl-card skl-stat" markdown="1">
<div class="skl-stat__icon" markdown="span">:material-robot-outline:</div>
<div class="skl-stat__num">2</div>
<div class="skl-stat__label">CI-graded tools</div>
</div>
</div>

<h2 class="skl-section-title">What makes this different</h2>
<p class="skl-section-sub">Four ideas run through every module and exercise. This is where the "write your first skill" tutorials stop and this workshop starts.</p>

<div class="skl-diffs" markdown="1">
<div class="skl-card skl-diff" markdown="1">
### Ablation as a ship gate
A skill's value is the *delta* between the agent with it and without it. You run skills with-vs-without and read the lift before anything is allowed to ship.
</div>
<div class="skl-card skl-diff" markdown="1">
### Eval-as-contract
`EVAL.yaml` isn't a test you write after the fact — it's the contract for what the skill is *for*. A failing eval is a spec violation, not a flaky test.
</div>
<div class="skl-card skl-diff" markdown="1">
### Governance tiers
Experimental, team, and org-default skills — each with ownership, a review policy, and a promotion path between tiers. Not every skill deserves the same trust.
</div>
<div class="skl-card skl-diff" markdown="1">
### The retirement stage
Libraries rot. You practice the full create → review → retire lifecycle, including the call to kill or consolidate a skill that no longer earns its keep.
</div>
</div>

<h2 class="skl-section-title">The six modules</h2>
<p class="skl-section-sub">Concept first, then a hands-on exercise for each. Work them in order.</p>

<div class="skl-modules" markdown="1">
<div class="skl-card skl-module" markdown="1">
<div class="skl-module__head" markdown="1">
<div class="skl-module__icon" markdown="span">:material-lightbulb-on-outline:</div>
<p class="skl-module__title">Module 1 — Why Skills</p>
</div>
<p class="skl-module__desc">A skill's value is the delta it creates. Learn to tell a skill that earns its context cost from one that quietly makes the agent worse.</p>
<div class="skl-module__foot" markdown="span">
<span class="skl-module__time">~6 min read</span>
[Start :material-arrow-right:](modules/01-why-skills.md){ .skl-module__link }
</div>
</div>

<div class="skl-card skl-module" markdown="1">
<div class="skl-module__head" markdown="1">
<div class="skl-module__icon" markdown="span">:material-file-tree:</div>
<p class="skl-module__title">Module 2 — Anatomy of a Skill</p>
</div>
<p class="skl-module__desc">The three progressive-disclosure layers, and how to match each piece of content to the cheapest layer that can hold it.</p>
<div class="skl-module__foot" markdown="span">
<span class="skl-module__time">~5 min read</span>
[Start :material-arrow-right:](modules/02-anatomy.md){ .skl-module__link }
</div>
</div>

<div class="skl-card skl-module" markdown="1">
<div class="skl-module__head" markdown="1">
<div class="skl-module__icon" markdown="span">:material-target:</div>
<p class="skl-module__title">Module 3 — Writing Skills That Trigger</p>
</div>
<p class="skl-module__desc">The description is a trigger, not a summary. Signal versus noise, and why reaching for caps-lock is a smell.</p>
<div class="skl-module__foot" markdown="span">
<span class="skl-module__time">~6 min read</span>
[Start :material-arrow-right:](modules/03-writing-skills.md){ .skl-module__link }
</div>
</div>

<div class="skl-card skl-module" markdown="1">
<div class="skl-module__head" markdown="1">
<div class="skl-module__icon" markdown="span">:material-bookshelf:</div>
<p class="skl-module__title">Module 4 — Designing the Library</p>
</div>
<p class="skl-module__desc">Three governance tiers, config inheritance, and the context economics of curating an org-default set.</p>
<div class="skl-module__foot" markdown="span">
<span class="skl-module__time">~5 min read</span>
[Start :material-arrow-right:](modules/04-library-design.md){ .skl-module__link }
</div>
</div>

<div class="skl-card skl-module skl-module--core" markdown="1">
<div class="skl-module__head" markdown="1">
<div class="skl-module__icon" markdown="span">:material-flask-outline:</div>
<p class="skl-module__title">Module 5 — Evals and Ablation</p>
<div class="skl-badge" markdown="span">:material-star: Core</div>
</div>
<p class="skl-module__desc">The eval is the skill's contract. Task tests versus quizzes, and ablation as the ship gate that proves lift.</p>
<div class="skl-module__foot" markdown="span">
<span class="skl-module__time">~5 min read</span>
[Start :material-arrow-right:](modules/05-evals-and-ablation.md){ .skl-module__link }
</div>
</div>

<div class="skl-card skl-module" markdown="1">
<div class="skl-module__head" markdown="1">
<div class="skl-module__icon" markdown="span">:material-shield-check-outline:</div>
<p class="skl-module__title">Module 6 — Governance and the Lifecycle</p>
</div>
<p class="skl-module__desc">Ownership, review policy, and the create → review → retire lifecycle that most guidance skips entirely.</p>
<div class="skl-module__foot" markdown="span">
<span class="skl-module__time">~6 min read</span>
[Start :material-arrow-right:](modules/06-governance-lifecycle.md){ .skl-module__link }
</div>
</div>
</div>

<h2 class="skl-section-title">Before you start</h2>

<div class="skl-notes" markdown="1">
<div class="skl-card skl-note" markdown="1">
<div class="skl-note__head" markdown="span">:material-clock-outline: Pre-work required</div>
<p>Ten minutes of setup: clone the repo, create a Python environment, and confirm the three gates (sanitize, validate, eval) run green. Begin on the <a href="setup/">Setup</a> page.</p>
</div>
<div class="skl-card skl-note" markdown="1">
<div class="skl-note__head" markdown="span">:material-account-check-outline: Who it's for</div>
<p>Practitioners who already have agents in the loop and are accumulating skills faster than they can reason about them. No specific vendor's agent required — everything runs in demo mode on the open <a href="https://agentskills.io">Agent Skills standard</a>.</p>
</div>
<div class="skl-card skl-note" markdown="1">
<div class="skl-note__head" markdown="span">:material-close-circle-outline: What this is not</div>
<p>Not a "write your first <code>SKILL.md</code>" tutorial and not a skill directory or marketplace. We start where those stop and teach the operating discipline that keeps a library healthy.</p>
</div>
</div>
