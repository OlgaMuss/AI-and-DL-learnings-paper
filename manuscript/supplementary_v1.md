<!-- Supplementary Material v1, 18 Nov 2026. Analyses moved from the manuscript because the discussion does not rest on them, or because they check the main results. Each section gives why the analysis was run, how, and what it showed. Every number comes from output/paper_numbers.csv or the tables in output/tables (GitHub, Muss & Leisten, 2026). Markers: [A VALIDER] decision for Olga, [A COMPLETER] missing. -->

# Supplementary Material

**AI and Digital Literacy Curriculum Development: Learnings from Implementation**

All analyses are exploratory. The main models are described in section 2.5 of the manuscript. GLMM = binomial generalized linear mixed model (lme4), LMM = linear mixed model (lmerTest), LRT = likelihood ratio test, pp = percentage points, CI = 95% confidence interval, CrI = 95% credible interval. Full model outputs and all tables are in the GitHub repository (Muss & Leisten, 2026).

---

## S1. Missing tests

**Why.** Not every student took all four knowledge tests. The mixed models use every available answer, so they remain unbiased only if the students who missed a test did not differ systematically from those who took them all (*missing at random*). If, for example, students who knew less had skipped the later tests, the later tests would look better than they were. A difference between the teachers' classes in missed tests could also distort the teacher comparison.

**How.** We compared pre-test % correct between students who took all four tests and students who missed at least one later test (Mann–Whitney U test), and tested whether missed tests were more frequent in one teacher's classes (Fisher's exact test).

**Results.** Of the 57 students with a pre-test, 21 missed at least one later test. At pre-test, they answered slightly fewer items correctly than the 36 students who took all four tests (22.4% vs. 26.5%), but the difference was not significant (p = .30). Missed tests were not more common in one teacher's classes (p = .79). Missing tests are therefore unlikely to have biased the estimates much. One further participant took no knowledge test at all and contributes only to the questionnaire analyses.

## S2. Reliability of the measures and model checks

**Why.** The knowledge test was assembled for this study from two validated tests and new items, so its reliability had to be estimated. The mixed models also rest on assumptions that need checking before their estimates can be trusted.

**How.** Reliability of the knowledge test was estimated with KR-20 (the version of Cronbach's α for items scored right or wrong) for all 23 items and for each domain at each time point, and reliability of the MAILS with Cronbach's α. We computed item difficulty and item–rest correlations. For the GLMMs, we checked convergence and singular fits, and compared 500 data sets simulated from the main model with the observed % correct per item × time point and per student (parametric bootstrap). For the Bayesian models, we used posterior predictive checks and required R̂ ≤ 1.01 and no divergent transitions (4 chains; Vehtari et al., 2021). We tested the normality of random effects and LMM residuals (Shapiro–Wilk).

**Results.**

**Table S1.** Reliability per time point (number of students in parentheses).

| Measure | Pre-test (W1) | Mid-test (W4) | Post-test (W7) | Follow-up (≈W14) |
| --- | --- | --- | --- | --- |
| KR-20, all 23 items | .69 (43) | .78 (49) | .77 (52) | .72 (48) |
| KR-20, AI literacy (13 items) | .65 (43) | .61 (49) | .65 (52) | .60 (48) |
| KR-20, technical literacy (10 items) | .50 (57) | .70 (49) | .60 (52) | .60 (48) |
| Cronbach's α, MAILS (10 items) | .81 (57) | .72 (50) | .81 (53) | — |

Reliability was moderate for the whole test and lower for the shorter domain scales, which is expected with 10–13 items. Technical literacy at pre-test was lowest (.50), when many students answered "I don't know". Five items had an item–rest correlation below .20 at post-test (S10).

All frequentist models converged. Of the observed % correct values, 95% per item × time point and 95% per student lay inside the range simulated from the main GLMM. In the Bayesian main model, 99% and 100% lay inside the posterior predictive range. Random effects did not depart from normality (students p = .60, items p = .08), nor did the LMM residuals (p = .64). All Bayesian models reached R̂ ≤ 1.01 with no divergent transitions (largest R̂ = 1.010, for the pressure model).

## S3. Robustness of the main learning results to the model

**Why.** The GLMM is one of several reasonable ways to model the answers. If a result depended on that choice, it would be fragile. We therefore repeated the main analyses with two models that make different assumptions.

**How.** (i) An LMM on each student's % correct per time point, with a random intercept per student (Satterthwaite F-tests and contrasts). Unlike the GLMM, it treats all items as equally difficult and assumes normally distributed residuals. (ii) A Bayesian GLMM (bambi and PyMC, default weakly informative priors) with random intercepts for students and random intercepts and time-point slopes for items. Bayesian results are the posterior mean with its CrI and *p-like* = 2 × min[P(effect > 0), P(effect < 0)], a counterpart of the two-sided p-value. Retention was estimated per cohort with time point × cohort in the GLMM, and again with the first cohort's unsupervised follow-up excluded.

**Results.**

**Table S2.** Pre- to post-test gains (pp) in the three models.

| Effect | GLMM | Bayesian GLMM | LMM |
| --- | --- | --- | --- |
| All students | +9.8 [5.1, 14.5] | +8.7 [5.4, 11.9] | +9.0 [4.8, 13.2], F(3, 149.1) = 9.32 |
| Teacher 1 minus Teacher 2 | +9.2 [1.6, 16.9], p = .018 | +7.0, p-like = .035 | +7.9, p = .06 |
| AI literacy | +5.1 [−0.4, 10.5], p = .07 | +4.7 [0.3, 8.8], p-like = .04 | +5.1, p = .050 |
| Technical literacy | +15.3 [7.7, 22.9], p < .001 | — | — |

The three models agreed on the overall gain. The teacher difference was somewhat smaller in the Bayesian model and the LMM. The AI-literacy gain was borderline in all three. Retention from post-test to follow-up was close to zero for all students (+0.7 pp, [−4.2, 5.7], p = .77), for the unsupervised first cohort (+2.1 pp, [−4.1, 8.3], p = .51) and for the supervised second cohort (−0.8 pp, [−7.5, 5.9], p = .82), with no difference between cohorts (+2.9 pp, p = .50). Without the unsupervised follow-up, retention was the same (+0.7 pp, [−5.7, 7.0], p = .84).

## S4. Guessing and "I don't know"

**Why.** Students could answer "I don't know" (IDK). Chance applies only to committed answers: a student guessing among four options is right on 25% of them. A drop in IDK answers can therefore raise % correct through guessing alone. We needed to know how much of the gain could come from that.

**How.** (i) An upper bound: if every IDK answer that disappeared between pre- and post-test had become a random guess, % correct would rise by a quarter of the drop in IDK. (ii) A guessing-corrected score per student, % correct − % incorrect / 3 (formula scoring; Frary, 1988), which is 0 on average under pure guessing whatever the IDK rate, analysed with the LMM. (iii) Multinomial mixed logit models (mclogit; Elff, 2022; penalized quasi-likelihood, Wald tests; and a Bayesian categorical model in bambi), which model correct, incorrect and IDK answers jointly, with IDK as the reference category. Their two equations, correct vs. IDK and incorrect vs. IDK, give accuracy among committed answers, which we compared with the chance odds of 1 : 3.

**Results.** In the multinomial model, from pre- to post-test, the odds of a correct rather than an IDK answer more than doubled (OR = 2.21, [1.74, 2.80], p < .001), and the odds of an incorrect rather than an IDK answer rose less (OR = 1.62, [1.30, 2.02], p < .001). Learning therefore mainly replaced IDK answers with correct ones.

If all disappearing IDK answers had been guesses, % correct would have risen by only 2.4 pp, against the observed 9.8 pp. The guessing-corrected score increased by +8.8 points ([4.1, 13.5], p < .001). In the multinomial model, accuracy among committed answers improved (correct vs. incorrect: OR = 1.37, [1.10, 1.68], p = .004) and lay above chance at pre-test (odds 1.86 times the chance odds, p < .001) and post-test (2.54 times, p < .001). The Bayesian multinomial model gave the same odds ratios with wider intervals for the comparison with chance: above chance at post-test (2.47 times, CrI [1.24, 4.84]) but not clearly at pre-test (1.82, [0.91, 3.58]). The gain was therefore not explained by extra guessing.

## S5. Teachers, classes and domains in detail

**Why.** The main text reports the difference between the two teachers' students and between AI and technical literacy. This section shows whether these differences held in each class, in each domain, and after correcting for guessing.

**How.** Multinomial models with time point × teacher (S4). GLMMs with time point × class, and with time point × domain × teacher plus time point × cohort (random intercepts for student and student × domain). Guessing-corrected scores were analysed per teacher and per domain with the LMM (S4). Effect sizes per class follow section 2.5.2.

**Results.** In the multinomial model, the increase in correct relative to IDK answers was 2.77 times larger for Teacher 1 (95% CI [1.72, 4.46], p < .001), while the change in accuracy among committed answers did not differ (OR ratio = 1.12, [0.73, 1.69], p = .61).

Both of Teacher 1's classes improved (+12.9 and +15.1 pp, both p ≤ .002), and neither of Teacher 2's classes improved significantly (+3.4 and +6.1 pp, p ≥ .09). The teacher difference was similar in both cohorts (time point × teacher × cohort: χ²(4) = 8.16, p = .09). On the guessing-corrected score, Teacher 1's students improved clearly (+11.9, p < .001), Teacher 2's marginally (+5.9, p = .060), and the difference was not significant (+6.1, p = .16).

The difference between domains did not reach significance across all time points (time point × domain: χ²(3) = 4.75, p = .19), although the pre- to post-test contrast did (main text). The teacher difference appeared in both domains (time point × domain × teacher: χ²(3) = 0.69, p = .88). For technical literacy, Teacher 1's students gained +22.8 pp (d = 0.96) and Teacher 2's +8.4 pp (difference +14.4 pp, p = .019). For AI literacy, the gains were +7.9 pp (p = .035) and +2.4 pp (p = .50). On the guessing-corrected score, technical literacy improved clearly (+12.7, p < .001) and AI literacy marginally (+5.0, p = .10).

### Content categories

**Why.** The two domains each group several kinds of content. Figure 3 shows the seven content categories descriptively. This model tests whether they differed in how much they changed, and estimates each category's gain.

**How.** The GLMM of the main text with the seven categories instead of the two domains: time point × category and time point × (teacher + cohort), with random intercepts for students, items and item × time point (students with a recorded teacher, 4,623 answers). An LRT tested time point × category, and the pre- to post-test gain per category was corrected with Holm's method across the seven categories. With 2–5 items per category, the intervals are wide.

**Results.** The categories did not differ significantly in how much they changed (χ²(18) = 12.93, p = .80). Gains were largest for the three technical categories practised with the robot and smallest for generative AI and prompting (Table S3). Only the programming gain remained significant after correction.

**Table S3.** Pre- to post-test gain per content category (GLMM, typical student and item).

| Category | Items | % correct pre-test | % correct post-test | Gain (pp) [95% CI] | OR | p | Holm p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AI & machine-learning basics | 5 | 22.1 | 27.4 | +5.3 [−3.4, 13.9] | 1.33 | .233 | .699 |
| Generative AI & prompting | 3 | 20.8 | 23.7 | +2.9 [−7.6, 13.4] | 1.18 | .587 | .699 |
| AI limitations, ethics & impact | 5 | 17.3 | 22.9 | +5.5 [−2.2, 13.3] | 1.41 | .162 | .647 |
| Robot hardware | 2 | 24.0 | 31.6 | +7.7 [−6.5, 21.8] | 1.47 | .288 | .699 |
| Sensors | 2 | 36.7 | 53.8 | +17.1 [0.2, 34.0] | 2.01 | .047 | .236 |
| Programming | 4 | 23.2 | 39.8 | +16.7 [5.7, 27.7] | 2.20 | .003 | .021 |
| Microcontrollers | 2 | 15.9 | 33.8 | +17.9 [3.2, 32.6] | 2.70 | .017 | .102 |

## S6. Subjective AI literacy: robustness and single items

**Why.** The MAILS score is the mean of 10 items. We checked whether the rise held when items were modelled separately and in a Bayesian model, whether it differed between teachers or cohorts, and whether single MAILS items tracked the knowledge items that test the same ability.

**How.** An item-level LMM on the single ratings (random intercepts for students, items and item × time point) and a Bayesian LMM with the same fixed effects as the main model. Seven MAILS items were paired by content with the knowledge items assessing the same ability `[A VALIDER: pairing, mails_knowledge_mapping]`. For each pair, a GLMM on the matched knowledge items included the MAILS item split into a between-student and a within-student part (as in 2.5.3), with Benjamini–Hochberg (FDR) correction across the seven pairs.

**Results.** The rise in MAILS did not differ between teachers (F(2, 99.4) = 1.05, p = .35) or cohorts (F(2, 99.4) = 0.41, p = .66). The item-level and Bayesian models agreed with the main model (Bayesian: +1.15 points, CrI [0.69, 1.62]). None of the seven item pairs showed a within-student association after correction (all p_FDR ≥ .27). Figure S1 `[A COMPLETER: mails_items_vs_matched_knowledge figure from notebook 02]` shows each pair.

## S7. Predictors of learning: robustness and the factors that did not predict gains

**Why.** The pressure finding rests on one item and could reflect other student differences, differences between classes, or how the model handles students' individual change. The factors that did not predict gains are reported here in full.

**How.** The pressure model was refitted (i) adjusted for engagement and participation, (ii) with a random slope for each student's change over time (linear in weeks since the pre-test, uncorrelated with the intercept), (iii) as a Bayesian GLMM and as an LMM, and (iv) with pressure × teacher and pressure × cohort interactions. The other factors (engagement, participation, gender, age) were tested in the same way as pressure (section 2.5.4), and all six factors, including teachers' ratings, were corrected together (Benjamini–Hochberg).

**Results.** The pressure association held when engagement and participation were included (χ²(3) = 9.45, p = .024) and with random slopes (χ²(3) = 8.20, p = .042). The difference in gain between students 1 SD above and 1 SD below the mean in pressure was −8.6 pp ([−17.3, 0.1], p = .054) in the GLMM, −8.0 pp (CrI [−15.0, −0.6]) in the Bayesian model and −8.2 pp (p = .07) in the LMM. It did not differ between teachers (χ²(4) = 5.54, p = .236) or cohorts (χ²(4) = 5.05, p = .282).

Survey participation, our proxy for attendance, was associated with larger gains in the Bayesian model (+1 vs. −1 SD, pre-test to follow-up: +10.4 pp, CrI [1.9, 19.1]), but not in the LRT (χ²(3) = 6.88, p = .076, p_BH = .227; random slopes: p = .149). Engagement (χ²(3) = 1.33, p = .723), gender (χ²(3) = 4.44, p = .218) and age (χ²(3) = 3.02, p = .389) did not predict gains (all p_BH ≥ .43). Teachers' ratings of how much students learned in a lesson did not predict the gain on that lesson's items (χ²(1) = 0.04, p = .834; class × week Spearman r = .33, p = .19, n = 17).

## S8. Misconceptions: all items with concentrated wrong answers

**Why.** The main text describes the most informative misconceptions. This section lists every item whose wrong answers concentrated on one option, with the strength of evidence, so that readers can use them to build distractors or teaching material.

**How.** Per item, a χ² goodness-of-fit test (Monte Carlo p-values, FDR-corrected) compared the use of the three wrong options with equal use, and a Bayes factor (BF) from a Dirichlet–multinomial model expressed how many times more likely the data are under concentrated than under equal use (BF > 3 = moderate evidence). We also tested whether concentration changed over time, and whether students chose the same wrong option again when they answered an item wrongly twice (permutation test).

**Results.** For 17 of 23 items, wrong answers concentrated on one option (FDR < .05), 13 of them with BF > 3. No pattern changed significantly over time. Students chose their own earlier wrong option again in 52% of cases, against 40% expected by chance (p < .001).

**Table S4.** Items with concentrated wrong answers, ordered by the share of wrong answers on the most-chosen option.

| Item (learning point) | Correct answer | Most-chosen wrong answer | Share of wrong answers | BF |
| --- | --- | --- | --- | --- |
| PR4 Sequencing commands | `marty.walk(2); marty.turn("right", 90);` | `marty.walk("2 steps"); marty.turn("right 90 degrees");` | 65.6% of 125 | > 1,000 |
| CI31 Supervised = labelled data | Supervised learning | Reinforcement learning | 64.6% of 82 | > 1,000 |
| EA11 AI environmental impact | Power consumption for training is very high | Using confidential data to train AI is unobjectionable | 63.6% of 77 | > 1,000 |
| sensors\_2 Sensors sense, motors move (negatively worded) | Move a leg | Measure the brightness of a room | 62.6% of 99 | > 1,000 |
| PR1 What a command is | A single basic command | A saved sequence of commands | 59.8% of 82 | > 1,000 |
| PR3 If–else conditionals | Only when room is "dark" | Only when room is not "dark" | 59.3% of 27 | 3.1 |
| sensors\_1 Foot IR sensor detects obstacles | Detects obstacles or the edge of a surface | Moves the leg motors | 58.8% of 34 | 19.0 |
| AI\_DA09 AI = ability to learn | Learning ability and independence | Speed and ability to process data | 57.1% of 91 | > 1,000 |
| GA16 AI and jobs | Could put a human out of work | May not give the desired emotional expression | 54.0% of 113 | > 1,000 |
| GA13 Generative AI learns patterns | Learns from data and creates similar content | Determines relationships and classifies data | 52.5% of 61 | 3.8 |
| microcontrollers\_1 Processor runs the program | Main processor, Wi-Fi and Bluetooth | Converts the USB voltage | 51.6% of 64 | 114.2 |
| UA19 Reinforcement = trial and error | Learns by trial and error | Decides from previous experience and current state | 50.5% of 91 | 7.2 |
| CI29 Generative vs. classify | Generation | Classification | 47.5% of 61 | 4.6 |
| LLMdesign\_1 Vague prompts (negatively worded) | "Tell me about science." | A detailed role prompt with a word limit | 47.1% of 85 | 0.8 |
| GA04 Causes of hallucinations (negatively worded) | Trained with too much data | Trained with noisy or erroneous data | 46.6% of 88 | 1.6 |
| EA05 AI bias | Reproduces unconscious prejudices | Programmed to favour one user group | 44.2% of 52 | 3.0 |
| robotparts\_2 Hip motor lifts the leg | Moves the entire leg | Rotates the lower leg at the knee | 40.8% of 98 | 2.5 |

On the three negatively worded items in the table, the most-chosen wrong answer is a true statement about the topic, so these errors may come from misreading the negation rather than from a misconception (S10).

## S9. Weekly and end-of-project ratings in detail

**Why.** The main text reports the overall pattern of students' experience. This section gives the tests for each scale, the differences between classes, and the ratings that the discussion does not use.

**How.** For each of the six weekly scales, an LMM with week as a factor, teacher, cohort and week × teacher, and a random intercept per student (Satterthwaite F-tests, Holm correction across the six scales for each term). End-of-project ratings of liking, self-rated learning and difficulty were compared between teachers with cumulative-logit ordinal models (ordinal; Christensen, 2023), adjusted for cohort. The voice interaction with Marty and the teachers' reports were described without tests.

**Results.** Mean ratings across weeks (1–5; n = 60 students, 358 weekly reports) were 3.87 (SD = 0.80) for interest and enjoyment, 3.48 (SD = 0.89) for value, 3.88 (SD = 0.68) for competence, 4.03 (SD = 0.65) for keeping up, 3.98 (SD = 0.59) for having the information needed, and 2.03 (SD = 0.84) for pressure. The two-item scales were reliable (interest and enjoyment α = .83, value α = .83).

Ratings changed over the weeks for interest and enjoyment (F(6, 279.9) = 6.23, Holm p < .001), competence (F(6, 282.5) = 5.11, p < .001), keeping up (F(6, 281.8) = 4.49, p < .001) and having the information needed (F(6, 284.2) = 3.86, p = .003). Having the information needed dipped from week 4 to week 5 and recovered by week 7 (first to last week: 0.00, [−0.27, 0.27]). Value (F(6, 280.0) = 1.95, Holm p = .145) and pressure (F(6, 282.2) = 1.22, p = .296) showed no evidence of change.

Pressure was higher in Teacher 2's classes (M = 2.35 vs. 1.78, F(1, 53.3) = 8.53, Holm p = .031), and the weekly course of interest and enjoyment differed between teachers (week × teacher: F(6, 279.9) = 3.16, Holm p = .031). Value was higher in the first cohort (F(1, 53.7) = 8.78, Holm p = .027). With two teachers and four classes, these are differences between classes and cannot be attributed to the teachers.

At the end of the project, 71.2% of students said they had learned a lot or very much (M = 3.8, SD = 0.9) and 61.5% found the project easy or very easy (M = 3.5, SD = 1.0). The ordinal models showed no evidence that liking (OR = 0.57, [0.18, 1.72], p = .315), learning (OR = 0.63, [0.20, 1.90], p = .414) or difficulty (OR = 0.65, [0.22, 1.88], p = .424; n = 50) differed between teachers, although the intervals are wide. The voice interaction with Marty was rated lower than the project: 48.1% liked it (M = 3.5, SD = 1.0), 32.7% said it taught them about microcontrollers (M = 3.2, SD = 1.0), and 59.6% said that everyone in their group talked to Marty at least somewhat equally (M = 2.7 on a 1–4 scale). Both teachers rated students' engagement as similar to other lessons (M = 3.40 and 3.42) and how much students learned as high (4.10 and 3.67).

## S10. Post hoc analyses of the curriculum and the test

These five analyses were decided after the main results were known, to inform the discussion. They are post hoc and exploratory, and their p-values are descriptive. **Table S5** lists the six LRTs with Holm-adjusted p-values.

**Table S5.** Post hoc likelihood ratio tests.

| Analysis | Test | χ² (df) | p | Holm p | Students |
| --- | --- | --- | --- | --- | --- |
| Robot building | time point × cohort, robot-hardware items | 1.72 (3) | .634 | 1 | 58 |
| Teaching time | time point × minutes taught | 0.52 (1) | .473 | 1 | 57 |
| Teaching time | same, without robot-hardware items | 0.42 (1) | .519 | 1 | 57 |
| Pressure within class | time point × pressure (class-centred) | 11.22 (3) | .011 | .063 | 57 |
| Lesson attended | time point × attended | 0.95 (1) | .330 | 1 | 56 |
| Lesson interest | time point × interest (within student) | 1.40 (1) | .236 | 1 | 56 |

### S10.1 Robot building

**Why.** Only the first cohort built the robot in week 1 (33.5 minutes on the two robot-hardware concepts). If building helped, that cohort should have gained more on the robot-hardware items.

**How.** A GLMM on the two robot-hardware items with time point × cohort and teacher.

**Results.** The gain did not differ between cohorts (n = 402 answers). From pre- to post-test, the first cohort gained +8.5 pp ([−8.3, 25.3]) and the second +7.3 pp ([−11.4, 25.9]). With two items the intervals are wide, and cohort is confounded with season and with the teachers' second delivery.

### S10.2 Teaching time

**Why.** Concepts received very different amounts of lesson time. If time mattered, items whose concept was taught for longer should show larger gains.

**How.** A GLMM on all items at pre- and post-test with time point × minutes taught (minutes per item and cohort, log-transformed and standardised) and time point × (teacher + cohort). It was repeated without the robot-hardware items, whose time differed by cohort.

**Results.** Items taught for longer did not show clearly larger gains: +7.9 pp ([0.9, 14.9]) for items taught 1 SD below the mean time and +11.3 pp ([3.9, 18.6]) for items 1 SD above. The result was the same without the robot-hardware items. With one item per concept, this test has little power.

### S10.3 Item quality

**Why.** Four items had a negated stem ("which is *not*…"), which item-writing guidelines advise against (Haladyna et al., 2002), and some items discriminated poorly. Weak items add noise and can hide learning.

**How.** We flagged items that were negatively worded or had an item–rest correlation below .20 at post-test, and re-estimated the main gain without them, and on the negatively worded items alone.

**Results.** Nine items were flagged: the four negatively worded items and five items with low discrimination. Without them, the pre- to post-test gain was +15.5 pp ([8.5, 22.5]), against +9.5 pp ([4.8, 14.3]) for all 23 items on the same 58 students. On the four negatively worded items alone, students did not improve (−1.2 pp, [−9.2, 6.9]). The flagged items therefore lowered the measured gain.

### S10.4 Pressure within classes

**Why.** Pressure was higher in Teacher 2's classes, whose students also gained less. The pressure association could therefore reflect a difference between classes rather than between students.

**How.** Pressure was centred on each class's mean, and the GLMM included time point × class-centred pressure and time point × class.

**Results.** Students who felt more pressure than their classmates still gained less (+1 SD vs. −1 SD: −8.8 pp, [−17.4, −0.1]). The pressure association is therefore not only a difference between classes.

### S10.5 Lesson experience

**Why.** If experiencing a lesson mattered, students should gain more on the items of lessons they attended, and of lessons they found more interesting than usual.

**How.** Each item was linked to the week its concept was taught. On pre- and post-test answers, a GLMM tested time point × attended (whether the student filled in that week's survey, adjusted for overall participation) and time point × interest in that lesson relative to the student's own average (within-student), with the student's average interest as a separate term.

**Results.** Students did not gain more on the items of lessons they attended (−6.7 pp, [−20.1, 6.6]) or of lessons they found more interesting than usual (−6.2 pp, [−14.3, 2.0]).

## S11. Stability of single answers, gains per item and pressure

**Why.** The group gain of about 10 pp says nothing about how stable students' knowledge was. To interpret it (discussion 4.1–4.3 and 4.5), we followed each student's answer to each item over time, estimated how much students really differed in how much they learned, and looked at gains per item and at what pressure was related to.

**How.** Descriptive. (i) Transitions of each student × item answer between pre- and post-test, and from post-test to follow-up. (ii) The SD of students' gains compared with the SD expected from measurement noise alone, simulated from each student's pre-test score with 23 items. (iii) Gain per item and per domain. (iv) Conversion of pre-test "I don't know" answers per teacher. (v) Spearman correlations of mean weekly pressure with pre-test and post-test knowledge, gain and engagement.

**Results.** Of 1,137 pre- to post-test answer pairs, the answers correct at pre-test were correct again at post-test in 53.5% of cases, had become wrong in 33.1% and "I don't know" in 13.4%. Of the pre-test "I don't know" answers, 24.8% became correct, 30.5% wrong and 44.6% stayed "I don't know". In total, 235 answers became correct and 132 stopped being correct. Of the answers that became correct by post-test, 46.1% were still correct at follow-up (n = 191), against 71.1% of answers correct at both pre- and post-test (n = 135).

The spread of individual gains (SD = 16.4 pp, n = 50) was only somewhat larger than the spread expected from measurement noise alone (13.5 pp), leaving about 9.3 pp of true variation between students.

Students turned 55.4% of their pre-test "I don't know" answers into an answer at post-test, of which 44.8% were correct (Teacher 1's classes: 62.2%, of which 47.1% correct; Teacher 2's classes: 47.4%, of which 41.4% correct).

Gains varied between items from −10.8 to +49.3 pp. The largest gain was on the loops item (PR2). Without it, technical items gained 10.9 pp on average against 5.1 for AI items.

Mean weekly pressure was unrelated to pre-test knowledge (ρ = .15, p = .275, n = 56) and to engagement (ρ = −.01, p = .930, n = 58), and negatively related to post-test knowledge (ρ = −.30, p = .031, n = 52) and to the gain (ρ = −.32, p = .022, n = 50).


## S12. Rescoring two contestable items

**Why.** For two AI-literacy items, the most-chosen wrong answer (S8) can be defended as correct, which also shows how quickly items about AI become outdated (discussion 4.6). AI_DA09 asks what distinguishes AI from earlier IT applications. The key is "learning ability and independence", but the most-chosen wrong answer, "speed and ability to process data", also describes AI systems, and a released language model does not learn from use unless it is retrained. GA16 asks which ethical problem arises when a company replaces human voice actors with AI. The key is job loss, but the most-chosen wrong answer, "AI might not provide the desired emotional expression", can be read as an ethical concern, close to the emotional risks of AI chatbots, such as over-reliance, that the curriculum discussed. We checked whether any result depends on these two keys.

**How.** Answers choosing the alternative option were rescored as correct, for each item alone and for both together, so that each of these items had two correct options out of four (50% expected from guessing). On the rescored data we refitted the GLMMs for time point, time point × teacher, time point × domain (without teacher terms) and time point × content category, with the same random effects as in the main text, and compared them with the same models under the original key (script `analysis/scripts/rescore_two_items.R`; outputs `output/tables/supp_rescore_*.csv`).

**Results.** Rescoring changed the two items a lot but the results very little (Table S6). Under the original key, 14.0% of all answers to AI_DA09 were correct at pre-test and 23.1% at post-test. With the alternative answer counted as correct, these became 43.9% and 48.1%, so the item's gain fell from +9.1 to +4.2 pp. For GA16, 28.1% of answers were correct at pre-test and 17.3% at post-test, and with rescoring 54.4% and 46.2%: the item still declined, by 8.2 instead of 10.8 pp. Across all 23 items, rescoring both items raised the estimated % correct by about 2.5 pp at every time point, and left the gain, retention, the teacher difference, the gap between AI and technical literacy and the content-category results practically unchanged. The misconceptions reported for these two items in the main text therefore partly reflect the items rather than the students.

**Table S6.** Main results under the original key and with the two items rescored (GLMM, pp, 95% CI).

| Result | Original key | AI_DA09 rescored | GA16 rescored | Both rescored |
| --- | --- | --- | --- | --- |
| % correct at pre-test | 21.5 [16.0, 28.4] | 22.9 [17.0, 30.0] | 22.7 [16.8, 29.9] | 24.0 [17.9, 31.5] |
| % correct at post-test | 31.3 [24.0, 39.7] | 32.6 [25.0, 41.1] | 32.7 [25.1, 41.3] | 33.9 [26.1, 42.7] |
| Time point, LRT | χ²(3) = 23.81, p < .001 | χ²(3) = 22.64, p < .001 | χ²(3) = 24.21, p < .001 | χ²(3) = 23.00, p < .001 |
| Gain pre- to post-test | +9.8 [5.1, 14.5] | +9.7 [5.0, 14.4] | +10.0 [5.3, 14.7] | +9.9 [5.1, 14.6] |
| Retention post-test to follow-up | +0.7 [−4.2, 5.7] | +0.6 [−4.4, 5.6] | +0.8 [−4.1, 5.8] | +0.7 [−4.4, 5.7] |
| Teacher 1 − Teacher 2 gain | +9.2 [1.6, 16.9] | +9.7 [1.9, 17.5] | +9.3 [1.6, 17.1] | +9.8 [1.9, 17.6] |
| AI-literacy gain | +5.1 [−0.2, 10.3] | +4.8 [−0.6, 10.2] | +5.4 [−0.1, 10.9] | +5.1 [−0.5, 10.7] |
| AI − technical literacy gain | −11.3 [−20.2, −2.4] | −11.6 [−20.6, −2.7] | −10.9 [−19.9, −1.9] | −11.2 [−20.2, −2.2] |
| AI and machine-learning basics gain | +5.3 [−3.4, 13.9] | +4.6 [−4.7, 14.0] | +5.2 [−3.5, 14.0] | +4.6 [−4.8, 14.0] |
| AI limitations, ethics and impact gain | +5.5 [−2.2, 13.3] | +5.5 [−2.2, 13.2] | +6.1 [−2.6, 14.9] | +6.1 [−2.5, 14.8] |
| Time point × category, LRT | χ²(18) = 12.93, p = .796 | χ²(18) = 13.71, p = .748 | χ²(18) = 11.49, p = .873 | χ²(18) = 12.24, p = .834 |

The domain model here has no teacher terms, so its original-key values differ slightly from Section 3.4 of the main text (which adjusts for teacher and cohort). Only the comparison across columns matters. In every version, programming was the only category whose gain remained significant after Holm correction.


## S13. Learning-point profiles

**Why.** The overall gain does not say which learning points were learned, how firmly, or whether the test could tell. To relate the curriculum, its delivery and its assessment to outcomes (discussion 4.2), we describe each learning point by how it was taught, how its item worked and how students' answers changed.

**How.** For each of the 23 items, we took from the curriculum files the week its learning point was introduced, the planned teaching time (mean of the two cohorts; robot building ran in one cohort only) and the share of that time spent on hands-on activities (slides whose activity type was hands-on, practice, game or programming). From the item analysis (S2, S8, S12) we took negative wording, low discrimination at post-test (corrected item–total correlation below .2), a contestable answer key, and whether wrong answers concentrated on one option (FDR < .05). Outcomes are the % correct and % "I don't know" of all answers at each time point. Each learning point was then read with fixed rules: items with a problem were not interpreted, a pre-test of at least 45% with a gain under 10 pp meant largely known before, a pre- to post-test gain of at least 10 pp meant learned, and a follow-up within 5 pp of the post-test meant retained. With one item per learning point and about 50 students per test, each % has a 95% CI of up to about ±14 pp, so these readings describe the items and do not test them (script `analysis/scripts/learning_point_profile.py`; Figure 10 from `analysis/scripts/fig10_learning_points.py`; output `output/tables/learning_point_profile.csv`).

**Results.** Ten of the 23 items could not be interpreted. Of the other 13 learning points, five were learned and retained, three learned and partly lost, two largely known before, and three not learned, two of them with a persistent misconception (Figure 10, Table S7). Teaching time and the share of hands-on time did not line up with these readings: the longest hands-on activity (sequencing commands, 30 minutes) showed no gain, while several learning points taught in under 10 minutes of presentation were learned. The vague-prompt item had no "I don't know" option at pre-test.

**Table S7.** Learning-point profiles (% of all answers; * wrong answers concentrated on one option, FDR < .05).

| Learning point (week) | Teaching time, min (hands-on %) | Test item problems | % correct pre / post / follow-up | % IDK pre → post | Most-chosen wrong answer (% of wrong) | Reading |
| --- | --- | --- | --- | --- | --- | --- |
| What a prompt is (4) | 3 (0%) | – | 14 / 27 / 27 | 67 → 50 | A short text used to train the large language model. (45%) | Learned and retained |
| AI environmental impact (6) | 8 (0%) | – | 12 / 35 / 35 | 47 → 36 | In a social context, using confidential data to train and op… (64%*) | Learned and retained |
| What a command is (5) | 7 (20%) | – | 28 / 42 / 41 | 26 → 27 | A sequence of commands, saved so it can be easily run again … (60%*) | Learned and retained |
| Foot IR sensor detects obstacles (5) | 8 (74%) | – | 58 / 79 / 75 | 21 → 10 | To move the motors that make the robot's legs walk. (59%*) | Learned and retained |
| Processor executes the program (6) | 12 (0%) | – | 19 / 35 / 51 | 54 → 23 | It is the chip that converts the 5V voltage from the USB por… (52%*) | Learned and retained |
| AI bias & discrimination (4) | 4 (33%) | – | 25 / 36 / 31 | 49 → 48 | The algorithm was programmed to provide optimal results only… (44%*) | Learned, partly lost |
| Loops (5) | 9 (38%) | – | 12 / 62 / 53 | 42 → 12 | A function (40%) | Learned, partly lost |
| Microcontroller runs one program (6) | 5 (0%) | – | 18 / 40 / 33 | 53 → 19 | To move the robot's legs and arms. (41%) | Learned, partly lost |
| Generative vs classify/predict (2) | 12 (43%) | – | 53 / 60 / 52 | 25 → 17 | Classification (48%*) | Largely known before |
| If-else conditionals (5) | 3 (0%) | – | 49 / 48 / 62 | 37 → 35 | Only when the value of room is not "dark". (59%*) | Largely known before |
| Ethical challenges of GenAI (6) | 4 (0%) | – | 18 / 21 / 21 | 61 → 46 | Copyright issues, risks of false information, promotion of c… (37%) | Not learned |
| GenAI learns patterns from data (2) | 12 (43%) | – | 25 / 31 / 38 | 46 → 38 | Generative AI determines the relationship between data sets … (52%*) | Not learned, misconception persists |
| Sequencing commands (5) | 30 (100%) | – | 18 / 19 / 10 | 21 → 21 | marty.walk("2 steps"); marty.turn("right 90 degrees"); (66%*) | Not learned, misconception persists |
| AI = ability to learn (2) | 5 (0%) | contestable key | 14 / 23 / 31 | 32 → 33 | Speed and ability to process data (57%*) | Test problem: not interpretable |
| AI vs non-AI examples (2) | 12 (22%) | negative wording | 33 / 33 / 47 | 35 → 33 | Style change filters in applications such as Prisma, which u… (46%) | Test problem: not interpretable |
| Supervised = labelled data (2) | 44 (20%) | low discrimination | 21 / 31 / 31 | 40 → 29 | reinforcement learning (65%*) | Test problem: not interpretable |
| Reinforcement = trial & error (2) | 44 (20%) | low discrimination | 9 / 12 / 18 | 53 → 38 | The model makes decisions based on previous experience and c… (50%*) | Test problem: not interpretable |
| Causes of hallucinations (4) | 3 (0%) | negative wording | 18 / 19 / 15 | 49 → 36 | The model is trained using noisy or erroneous data. (47%*) | Test problem: not interpretable |
| Vague prompts → worse answers (4) | 3 (0%) | negative wording | 35 / 25 / 37 | 0 → 42 | "Act as an expert historian and summarize the main causes of… (47%*) | Test problem: not interpretable |
| AI & jobs (social impact) (6) | 4 (0%) | low discrimination, contestable key | 28 / 17 / 29 | 19 → 21 | AI might not provide the desired emotional expression. (54%*) | Test problem: not interpretable |
| PCB links leg motors & sensors (1) | 17 (100%) | low discrimination | 23 / 36 / 42 | 40 → 19 | Onboard computer that controls the robot. (38%) | Test problem: not interpretable |
| Hip motor lifts the leg (1) | 17 (100%) | low discrimination | 30 / 33 / 35 | 37 → 15 | rotate the lower leg at the knee (41%*) | Test problem: not interpretable |
| Sensors sense, motors move (5) | 2 (0%) | negative wording | 21 / 29 / 40 | 26 → 21 | Measure the brightness of the light in a room. (63%*) | Test problem: not interpretable |


## S14. The curriculum as planned and as delivered

**Why.** The discussion argues that a curriculum can only be evaluated if what students actually received is documented week by week (4.1, 4.2). This section gives that record for our curriculum.

**How.** Planned minutes come from the section times and slide-level activity types in the curriculum files (`data/raw/curriculum_by_slide.csv`; slides grouped into presentation, hands-on, discussion, and tests and questionnaires, with agenda, dividers and logistics left out). Both teachers used the same slides within a wave. Deviations come from the deck notes, the teachers' weekly reports and the research team's records. The curriculum was developed under real constraints: limited time, three consultations with the teachers, and the recombination of existing materials. `[A COMPLETER: teacher preparation and training, e.g. the video created for the teachers]` (script `analysis/scripts/curriculum_planned_vs_delivered.py`, output `output/tables/curriculum_planned_minutes.csv`).

**Results.** Hands-on time differed most between the waves in weeks 2 to 4, when wave 1 built and tested Marty and wave 2 played with pre-assembled robots. Weeks 5 to 7 used the same slides in both waves, but the LLM activities of weeks 6 and 7 ran differently in each wave because of time and technical problems (Table S8).

**Table S8.** The curriculum as planned and as delivered, per week.

| Week | Content as planned | Wave 1 (build), min: presentation / hands-on / discussion / tests | Wave 2, min: presentation / hands-on / discussion / tests | As delivered |
| --- | --- | --- | --- | --- |
| 1 | Project presentation, pre-test (T1), introduction to robots and Marty; wave 1 builds Marty's legs | 6 / 56 / 6 / 30 | `[A COMPLETER]` | Pre-test took about 20 of the planned 60 minutes. Wave 2 did not build Marty `[A COMPLETER: wave 2 week-1 deck not in the curriculum files]` |
| 2 | Introduction to AI and LLMs; wave 1 continues building, wave 2 plays with pre-assembled Martys (soccer challenge) | 55 / 55 / 5 / 10 | 90 / 29 / 10 / 10 | As planned |
| 3 | Review, introduction to LLMs; wave 1 builds legs and arms, wave 2 obstacle parkour | 34 / 90 / 4 / 10 | 96 / 6 / 18 / 10 | In wave 1, the LLM content of week 2 was retaught. The "AI or not AI" activity ran in wave 1 only |
| 4 | Limits of AI (bias, hallucinations, when not to use AI), mid-test (T4); wave 1 tests its Martys, wave 2 escape game | 25 / 42 / 25 / 45 | 60 / 18 / 21 / 44 | Shortened by the school's sports week. A lesson was postponed to week 5 `[A VALIDER: which content]`. The videos on bias and on when not to use AI were shown in class |
| 5 | Programming Marty in Blockly, sensors | 50 / 79 / 2 / 10 | 50 / 79 / 2 / 10 | Same slides and activities in both waves |
| 6 | Arduino and microcontrollers, AI ethics and safety, testing Marty's LLM | 77 / 42 / 6 / 10 | 77 / 42 / 6 / 10 | Wave 1 had time for only one predefined question without safeguards. Wave 2 compared answers with and without safeguards, but on an LLM not linked to Marty (technical problem) |
| 7 | Review, "Can Marty help us learn?" (mnemonics with an LLM), closing discussion, post-test (T7) | 22 / 44 / 22 / 45 | 22 / 44 / 22 / 45 | In wave 2, Marty's LLM did not work. Students continued Arduino programming and then used an LLM not linked to Marty |


## S15. Details moved from the main text

To keep the main text within the journal's length, the following details of the curriculum review, the measures and the analyses were moved here unchanged.

### S15.1 Curriculum search and review (Section 2.3, 4.1)

We started the curriculum development based on the OECD’s AI literacy framework (2025) and selected the “engaging with AI” level as our core focus, which requires learners to recognize AI’s presence, evaluate the accuracy and relevance of its outputs, and develop a fundamental understanding of the technical foundations of AI. We selected this level as an initial introduction to the topic, as students in our sample had no prior AI education. To create the learning materials, we searched for existing open-source AI literacy curricula. We used a combination of methods: personal recommendations (KI-Aufträge by University of Berlin, AI Adapt by Gillian Barber, Common Sense Media), a query on Elicit (What are existing open source and free AI literacy curriculums for primary, secondary and high schools? Which countries, language and age group they cover? what knowledge, competences, skills? How many cover Ethical AI and risks & benefits of AI?) (of the 10 curriculums identified, only MIT curriculums matched our age group and open-source free requirements), and targeted internet search (ENARIS by EPFL, Toddle 101 Course, code.org, Duke university, Georgia's AI4GA, AI pedagogy by Harvard, AI4k12). The search was done in English and probably missed resources in other languages. The goal was not to be exhaustive, but to find major curriculums in AI literacy to guide the teaching in the project. We reviewed 13 curricula in more detail (1: aiEDU, 2024; 2: Code.org, 2023; 3: Common Sense Education, 2023; 4: Day of AI, 2025; 5: Duke Libraries and CARADITE and Duke Center for Teaching and Learning, 2025; 6: AI4GA: Gelder et al., 2025; 7: ENARIS: Graz University of Technology et al., 2022; 8: AI Pedagogy Project: metaLAB (at) Harvard, 2023; 9: AI4K12: Touretzky et al., 2019, 2025) (ADAPT center, 2026; AI Pedagogy Project, 2026; AI4GA, 2026; AI4K12, 2026; aiEDU, 2026; Day of AI, 2026; Common sense media, 2026; Computingeducation, 2025; Duke Center for Teaching and Learning, 2026; MIT Media Lab, 2026; MIT RAISE, 2026; OECD, 2025; Roteco, 2026; Toddle, 2026). From these, we identified the topics covered, and selected those that matched with the OECD framework and the needs of the present study, namely: (i) what is AI, (ii) what is Machine Learning (ML), (iii) what are LLMs and how do they work, (iv) biases and hallucinations, (v) how to use LLMs and prompt engineering, (vi) AI ethics, and (vii) AI sustainability. We also added elements that we considered important and that were not part of any other curriculum. Specifically, we integrated social robots, LLM deception, and LLM safeguards. Having identified the curriculum topics, we refined and adapted the curriculum in an iterative process with the participating teachers to meet their needs (e.g., programming, sensors, microcontrollers, C++) and to align with existing teaching materials. Regarding technical literacy and programming, we included an introduction to Marty’s components (i.e., motors, sensors, onboard computers, and wiring) and to microcontrollers (e.g., Arduino), based on the participating teachers’ existing materials. We also included an introduction to programming that covered commands, parameters, variables, loops, if-else statements, and text-based programming in C++, based on teachers’ existing materials, robotical’s materials and newly created materials. Annexe 1 shows the learning points covered and Annexe 2 shows an overview of activities by week and group. The curriculum was developed under real constraints: limited time, three consultations with the teachers, and the recombination of existing materials. Supplementary Table S8 compares, for each week, the curriculum as planned and as delivered in the two waves.

Existing curricula were hard to reuse. Of the 13 curricula we reviewed, none could be used as it was. The material had to be up to date and include LLMs, be adapted to 13–14-year-olds, cover our learning objectives and fit our scheduled time, while remaining coherent, pedagogically sound and well paced. The Duke and Harvard curricula were too advanced. AI Adapt, AI4K12 and ENARIS were developed before the large public use of LLMs and did not cover some of our learning goals. Georgia's curriculum was too technical and long, while Common Sense Media's was too introductory. aiEDU focused on critical thinking about the application and use of AI in education, but not on how LLMs work. Berlin's curriculum proposed several interesting activities but also included Python, machine learning and data analysis exercises and project-based learning, while missing an explicit explanation of how LLMs work, ethics and sustainability. The MIT curricula were the best match, and we reused several of their activities. MIT's "The Brain Behind the Bot" had the best explanation of what an LLM is and how it works, but it lacked the connection to the larger concept of AI. We therefore combined elements from MIT's DAILy curriculum (what AI is, the difference between classifying and generating, the different types of machine learning) with the three steps of LLM development described in "The Brain Behind the Bot". To make the link, we reused the names of the learning types at the three stages: unsupervised, supervised and reinforcement learning. We also included elements from Code.org on biases and from the Toddle 101 Course on the uses of AI, which matched our desired level of detail and timing.

Several recent findings about AI chatbots and their effects on users were not covered in the existing curricula. One was the illusion of personalisation created by the introduction of "memory" in chatbots, while the underlying model does not change through the interaction with the user. This illusion may reinforce attachment and the impression of care and understanding, which might lead to excessive use, over-dependence and the displacement of human interactions. Some children and adolescents already prefer to talk to an AI than to a human (Internet Matters, 2025). Another was that there are several AI chatbots and many LLMs with different strengths and weaknesses. Testing different chatbots can help students understand how they work and reduce the risk of over-attachment. Chatbots can be modified by providing instructions, and most safeguards are implemented in this way. There are limits to how much a chatbot's behaviour can be steered, and the risk of manipulation may remain after safeguards are in place. More sophisticated safeguards exist, such as SCAFFOLD (Muss et al., 2026), which checks compliance at each turn, but they are not yet common. Hallucinations, the structural tendency of LLMs to generate plausible but inaccurate statements that need to be checked against external sources when accuracy matters, were covered in week 4.

### S15.2 Knowledge test: item sources and selection (Section 2.4)

We administered an objective multiple-choice measure of AI literacy using a 23-item scale. We operationalized AI literacy as curriculum-relevant knowledge across three related domains: general AI literacy (13 items), technical literacy (6 items), and programming literacy (4 items). Each item included four response options with one correct answer (coded as 1), and all items additionally offered an “I don’t know” option. This response was treated as incorrect in the main analyses because the option was included to reduce random guessing and to provide a more conservative estimate of objective knowledge. Students could obtain a total score ranging from 0 to 23. We also included two attention checks.

General AI literacy subscale. To evaluate objective, age-appropriate, and intervention-aligned AI knowledge, we developed a composite AI literacy subscale. Because participants lacked prior formal AI instruction, items were specifically selected to be self-contained and free from dependencies on external curricula, ensuring that performance accurately reflected content taught during our intervention rather than prior educational exposure. The majority of items were derived from the AI Competency Objective Scale (AICOS; Markus et al., 2025), a validated measure designed for broader AI literacy evaluation (). Because the original AICOS targeted adult populations across a longer battery, we selected a 10-item subset suited to our target cohort based on curriculum alignment, age appropriateness, and expected item difficulty (comprising six easy, three moderate, and one difficult item, with moderate and difficult items rephrased into simpler language). These items represented five AICOS subdomains: Detect AI (DA09), Create AI (CA12), Understanding AI (UA19), Ethics AI (EA05, EA11), and Generative AI (GA10, GA13, GA04, GA16, GA17).

To align the instrument with our specific instructional goals, we incorporated two machine learning items (CA29, CI31) from the middle-school-validated AI Literacy Concept Inventory (AI-CI; Zhang et al., 2025; ). These items were selected over other AI-CI questions because they evaluated core concepts addressed in our lessons rather than algorithm training routines, which were not covered in depth. The two AI-CI items were converted to a four-option multiple-choice format and translated into German. Finally, we constructed one new item addressing effective LLM prompt design—a key topic in our intervention that was insufficiently represented in available validated tools. In total, the 13-item AI literacy subscale represents a study-specific, curriculum-tied instrument engineered for this study rather than a general-purpose scale.

Technical literacy subscale. We operationalized technical literacy (i.e., "the ability to use, manage, assess, and understand technology"; UNESCO-UNEVOC, 2025) using six custom multiple-choice items matching the four-option structure of the AI literacy subscale. A custom scale was required because no pre-existing validated tool measured the domain-specific hardware and electronic concepts integrated into our social robot intervention (Marty platform). The six items were divided equally across three technical subdomains: Robot Hardware (two items, e.g., motor drive mechanics); sensory systems (two items, e.g., infrared sensors); and microcontrollers (two items; e.g., Arduino Nano ESP32) board. Consequently, this subscale served as a context-specific measure of technical knowledge regarding the specific robotic hardware used in the intervention.

Programming literacy subscale. To measure children’s coding knowledge, we created a four-item multiple-choice subscale. Existing standardized programming instruments were deemed unsuitable due to mismatches in target age groups (e.g., XXX) or divergence from our introductory curriculum goals (e.g. XXX). The items were designed to assess introductory, declarative coding concepts relevant to novice programmers across three areas: Conceptual Foundations (two items; e.g. commands and loops); Logic and Control Flow (one item; e.g., if-else structures); and Syntax and Sequence (one item; e.g., translating sequence into C++ code). `[A COMPLETER: the two "XXX" examples of existing programming instruments]`

### S15.3 Self-rated AI literacy and motivation (Section 2.4)

We assessed children’s self-reported AI literacy using the short version of the validated Meta AI literacy scale (MAILS; Carolus et al., 2023; Koch et al., 2024). The original MAILS was developed as a self-report instrument for German-speaking adults (Carolus et al., 2023), and a 10-item short version was later derived to represent the main dimensions of the full scale with good model fit (Koch et al., 2024). The reliability of the scale and its subscales is excellent (α > .90, Koch et al., 2024). However, because further validation of the short version has been recommended, and because the instrument was originally developed for adults, we use it here as an adapted self-assessment measure for a younger sample rather than as a fully established child measure.

The short MAILS covers the following subcompetencies: Detect AI (one item), Apply AI (one item), Understand AI (one item), AI Ethics (one item), Create AI (two items), AI Self-Efficacy (two items), and AI Self-Competency (two items). Items are phrased as first-person self-assessments (e.g., “I can tell if I am dealing with an application based on artificial intelligence”) and rated on an 11-point scale ranging from 0 (not at all) to 10 (very well). German and English versions of the scale are available, and we used the German wording in the present study (ref). Prior to administration, the items were reviewed for comprehensibility and age appropriateness for the participating students. All items are available in our OSF project (L. M. Leisten et al., 2025).

We assessed students’ motivational experience after each lesson using a short adapted questionnaire based on the Intrinsic Motivation Inventory (Deci & Ryan, 1985), the German short form developed by Wilde et al. (2009), and the extended short scale (EKIM) proposed by Heindl (2020). Because the original and extended versions were developed for different educational contexts, and because several items were adapted to better fit the present classroom setting, the resulting instrument should be understood as a study-specific measure informed by these frameworks rather than as a direct application of the validated original scales. The final survey comprised eight items assessing five motivation-related domains: enjoyment/interest (two items), perceived competence (two items), pressure/tension (one item), value/usefulness (two items), and information sufficiency/self-appraisal (one item).

Since the resulting scale included modified items, we calculated Cronbach’s α for the intrinsic motivation scale and each of its two-item subscales. Cronbach’s α was good for the intrinsic motivation scale (α = .83, 95% CI [.80, .85]), the interest/enjoyment subscale (α = .83, 95% CI [.79, .86]), and the value/usefulness subscale (α = .83, 95% CI [.80, .86]), and acceptable for the perceived competence subscale (α = .73, 95% CI [.67, .78]; see also Leisten et al., in prep.).

### S15.4 Students' and teachers' feedback (Section 2.4)

Students. Qualitative student feedback was collected after each lesson through two open-ended questions, asking students to report  two aspects they particularly liked about the lesson and two they found challenging or would have liked to see differently. We additionally assessed students’ quantitative evaluation of the entire curricula upon project completion (week 7) with three self-developed items, assessing enjoyment, perceived learning, and task difficulty (5-point Likert scale, their overall project experience on five-point Likert scales (1 = very bad/a lot/very easy, 5 = very good/a lot/very easy). Furthermore, students were invited to provide open-ended qualitative feedback regarding their favorite project elements, encountered challenges, and suggestions for future adjustments.

Teachers. Teachers’ feedback was collected after each lesson through a self-developed eight item scale, assessing perceived student engagement, the frequency of relevant student questions, ease of content delivery, ease of behavior management, and perceived student learning (1 = very little/very difficult, 5 = a lot/very easy). In addition to these quantitative metrics, three open-ended items asked teachers to identify two successful lesson features, two aspects that posed difficulties or required modification, and any additional process-related reflections. Teachers additionally completed the same items again after week 7, evaluating the entire curriculum.

### S15.5 Missing data, unsupervised follow-up and models (Section 2.5)

All models used every available answer, so students who missed a time point still contributed their other answers. This gives unbiased estimates if missing a test depends only on observed data (missing at random). Students who missed a test did not differ clearly from the others (Supplementary S1).

In the first cohort, the follow-up test (week 14) was completed without supervision, owing to an error in the procedure. All other tests were supervised. Because unsupervised students may look up answers, we report learning mainly as the change from pre- to post-test, which is unaffected. Retention (post-test to follow-up) is reported per cohort, and we repeated it with the first cohort's follow-up excluded.

We used binomial generalized linear mixed models [GLMM; lme4]. A GLMM is a logistic regression for repeated yes/no outcomes: it models the probability that an answer is correct, while random effects account for students differing in knowledge and items differing in difficulty. Models included time point as a fixed effect and random intercepts for students, items, and item × time point, so that each item could change differently over time. Teacher, cohort and domain (AI vs. technical literacy) entered as fixed effects and as interactions with time points. Effects were tested with likelihood ratio tests (LRT), which compare the fit of models with and without a term. For example, to test whether knowledge changed over time, we compared the model with time point to the same model without it, in which the probability of a correct answer is the same at all four time points. The model with time point always fits somewhat better, because it can follow random differences between tests. The LRT asks whether it fits better than such random differences would allow (a χ² test with one degree of freedom per parameter removed, three for time point). Changes between time points were computed as estimated marginal means [emmeans] and are reported in percentage points (pp) for a typical student on a typical item. Where several contrasts were tested together, p-values were Holm-corrected, a stepwise correction that controls the risk of any false positive and is less strict than Bonferroni.

For robustness, the main results were repeated with a linear mixed model (LMM) on each student's % correct and with a Bayesian GLMM, which make different assumptions. They gave similar estimates (Supplementary S3).

In the main models, "I don't know" (IDK) counted as incorrect. Because IDK is an opt-out, chance applies only to committed answers: a student guessing among four options is correct on 25% of them, so a drop in IDK can raise % correct through guessing alone. To see how knowledge increased, and how much of the gain guessing could explain, we modelled the three answer types jointly with multinomial mixed logit models and computed a guessing-corrected score (Supplementary S4).

For the effect sizes, for GLMMs, we report odds ratios (OR), the factor by which the odds of a correct answer change; OR = 1 means no change. ORs were converted to Cohen's d as d = ln(OR) × √3 / π (Chinn, 2000). This d describes the change for a single answer. For LMMs, Cohen's d is the change divided by the standard deviation (SD) of % correct, √(σ²student + σ²residual), which describes the change in a student's score. The two values differ for the same gain, because a student's % correct over 23 items varies less than single answers do. Values of 0.2, 0.5 and 0.8 are conventionally read as small, medium and large (Cohen, 1988).

The MAILS score (mean of 10 items, 0–10) at pre-, mid- and post-test was analysed with a linear mixed model (LMM; lmerTest) including time point, teacher and cohort and their interactions with time point, and a random intercept per student. Item-level and Bayesian versions of this model are reported in Supplementary S6. To relate subjective to objective AI literacy, we fitted a GLMM on the AI-literacy items at the three MAILS time points. Each student's MAILS score was split into a between-student part (their average) and a within-student part (their deviation from it at a given time point), both standardized. The within-student term tests whether students answered more items correctly at times when they rated themselves higher. Single MAILS items paired with the knowledge items that assess the same ability are analysed in Supplementary S6.

Student-level predictors were added to the GLMM as interactions with time point, with teacher and cohort in the model: engagement (weekly mean of the enjoyment, interest, usefulness and importance items), participation (number of weekly surveys completed, of seven, as a proxy for attendance), perceived pressure (weekly mean of "I felt under pressure"), gender and age. Continuous predictors were standardized, so effects compare students one standard deviation (SD) above vs. below the mean. To relate teachers' judgements to measured learning, each item was assigned to the week its concept was introduced. A GLMM on pre- and post-test answers then tested whether gains on a week's items depended on the teacher's rating of how much students learned in that lesson (time point × rating, with time point × teacher). The six tests of student and teacher factors were treated as one family and corrected with the Benjamini–Hochberg procedure (Benjamini & Hochberg, 1995). Robustness checks are in Supplementary S7.

For misconceptions, we tested per item whether incorrect answers concentrated on one distractor rather than being spread equally across the three. We used χ² goodness-of-fit tests with p-values computed by simulation (Monte Carlo) and FDR-corrected, and Bayes factors (BF) from a Dirichlet–multinomial model; a BF expresses how many times more likely the data are under concentrated than under equal use (BF > 3 = moderate evidence). We also tested whether this concentration changed over time, and whether students chose the same incorrect option repeatedly (permutation test, which compares the observed consistency with that of randomly reshuffled answers).

`[A COMPLETER: Supplementary tables of item statistics, answer types per item and full model outputs, exported from output/tables]`
