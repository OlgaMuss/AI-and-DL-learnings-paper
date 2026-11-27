# Supplementary S12: rescoring two contestable items (AI_DA09 option 3, GA16 option 1 also counted correct)
suppressPackageStartupMessages({library(lme4); library(emmeans)})
emm_options(lmer.df = "asymptotic")
ctrl <- glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))
a <- read.csv("data/intermediate/03_answers_model.csv")
a <- subset(a, occasion %in% c("T1", "T4", "T7", "T8"))
a$occasion <- factor(a$occasion, levels = c("T1", "T4", "T7", "T8"))
for (v in c("student", "item", "teacher", "wave", "domain")) a[[v]] <- factor(a[[v]])
CATS <- c("AI & machine-learning basics", "Generative AI & prompting", "AI limitations, ethics & impact",
          "Robot hardware", "Sensors", "Programming", "Microcontrollers")
a$category <- factor(a$category, levels = CATS)
ALT <- list(AI_DA09 = 3, GA16 = 1)
rescore <- function(d, items) {
  for (it in items) { k <- d$item == it & d$state == "wrong" & d$chosen == ALT[[it]]
    d$correct[k] <- 1; d$wrong[k] <- 0; d$state[k] <- "correct" }
  d }
K <- list("T7 - T1" = c(-1, 0, 1, 0), "T8 - T7" = c(0, 0, -1, 1))
pp <- function(x, lab, scen) { s <- as.data.frame(summary(x, infer = TRUE))
  data.frame(scenario = scen, quantity = lab, estimate = 100 * s$estimate, low = 100 * s$asymp.LCL, high = 100 * s$asymp.UCL, p = s$p.value, p_holm = NA) }
lrtp <- function(m0, m) { x <- anova(m0, m); c(x$Chisq[2], x$Df[2], x$`Pr(>Chisq)`[2]) }
out <- NULL; lr <- NULL; items <- NULL
SC <- list("Original key" = character(0), "AI_DA09 rescored" = "AI_DA09", "GA16 rescored" = "GA16", "Both rescored" = c("AI_DA09", "GA16"))
for (sn in names(SC)) {
  d <- rescore(a, SC[[sn]]); dt <- droplevels(subset(d, !is.na(teacher)))
  f <- function(fo, dd) { m <- glmer(fo, data = dd, family = binomial, control = ctrl); m@call$data <- dd; m }
  m0 <- f(correct ~ 1 + (1 | student) + (1 | item) + (1 | item:occasion), d)
  m1 <- f(correct ~ occasion + (1 | student) + (1 | item) + (1 | item:occasion), d)
  em <- emmeans(m1, ~ occasion, type = "response"); pr <- as.data.frame(summary(em))
  out <- rbind(out, data.frame(scenario = sn, quantity = paste("% correct", pr$occasion), estimate = 100 * pr$prob,
                               low = 100 * pr$asymp.LCL, high = 100 * pr$asymp.UCL, p = NA, p_holm = NA))
  out <- rbind(out, pp(contrast(regrid(em), method = K), c("Gain pre- to post-test", "Retention post-test to follow-up"), sn))
  m4 <- f(correct ~ occasion * (teacher + wave) + (1 | student) + (1 | item) + (1 | item:occasion), dt)
  m5_0 <- f(correct ~ occasion + domain + (1 | student) + (1 | item) + (1 | item:occasion), d)
  m5 <- f(correct ~ occasion * domain + (1 | student) + (1 | item) + (1 | item:occasion), d)
  out <- rbind(out, pp(contrast(regrid(emmeans(m4, ~ occasion * teacher)), interaction = list(occasion = K[1], teacher = "pairwise")), "Teacher 1 - Teacher 2 gain", sn))
  out <- rbind(out, pp(contrast(regrid(emmeans(m5, ~ occasion | domain)), method = K[1]), paste("Gain:", levels(d$domain)), sn))
  out <- rbind(out, pp(contrast(regrid(emmeans(m5, ~ occasion * domain)), interaction = list(occasion = K[1], domain = "pairwise")), "AI - Technical gain", sn))
  dct <- subset(dt, TRUE)
  m6_0 <- f(correct ~ occasion + category + occasion * (teacher + wave) + (1 | student) + (1 | item) + (1 | item:occasion), dct)
  m6 <- f(correct ~ occasion * category + occasion * (teacher + wave) + (1 | student) + (1 | item) + (1 | item:occasion), dct)
  g <- pp(contrast(regrid(emmeans(m6, ~ occasion | category)), method = K[1]), paste("Gain:", CATS), sn)
  g$p_holm <- p.adjust(g$p, "holm"); out <- rbind(out, g)
  lr <- rbind(lr, data.frame(scenario = sn, test = c("time point", "time point x teacher", "time point x domain", "time point x category"),
              rbind(lrtp(m0, m1), lrtp(update(m4, . ~ . - occasion:teacher), m4), lrtp(m5_0, m5), lrtp(m6_0, m6))))
  ri <- aggregate(correct ~ item + occasion, subset(d, item %in% names(ALT)), function(x) 100 * mean(x))
  items <- rbind(items, data.frame(scenario = sn, ri))
}
names(lr)[3:5] <- c("chi2", "df", "p")
write.csv(out, "output/tables/supp_rescore_estimates.csv", row.names = FALSE)
write.csv(lr, "output/tables/supp_rescore_lrt.csv", row.names = FALSE)
write.csv(items, "output/tables/supp_rescore_items.csv", row.names = FALSE)
print(lr, digits = 3); print(out, digits = 3); print(items, digits = 3)
