# Week 4: Security, CI/CD, AWS and Azure

**By Friday:** every learner's Copilot runs on AWS and Azure, deployed by one GitHub Actions pipeline that blocks a release when tests, evals or security checks fail.

| Day | Learn | Build | Break-it demo |
| --- | --- | --- | --- |
| 16 | OWASP Top 10 for LLM applications, injection defence, PII redaction, secrets, tool authorization, audit logs | Red-team a classmate's Copilot; fix the top three findings | A knowledge-base document that triggers a tool call |
| 17 | Dockerfile, GitHub Actions jobs, test and eval gates, GHCR, environments with approvals, OIDC cloud sign-in | Pipeline: test, eval gate, build, push | A long-lived cloud key leaking into a workflow log |
| 18 | AWS: Bedrock as a provider, ECS Express Mode, Secrets Manager, CloudWatch | `git push` deploys the Copilot to AWS | A deploy that succeeds while the health check fails |
| 19 | Azure: Azure OpenAI, Container Apps, Key Vault, Application Insights; traces and cost per request on both clouds | The same pipeline deploys to Azure; switch provider by configuration | Cost per request tripling after a prompt change |
| 20 | Demo Day | 8-minute demo, architecture defence, 1:1 mock interview | None |

## The pipeline

```
git push
  -> tests          (pytest, public + hidden)
  -> evals          (retrieval and agent thresholds)
  -> security       (injection suite, secret scan)
  -> build          (Docker image to GHCR)
  -> deploy         (AWS ECS Express Mode, Azure Container Apps)
```

- **One image, two clouds:** the image built on Day 17 is the one deployed on Days 18 and 19.
- **No stored cloud keys:** GitHub Actions signs in to both clouds with OIDC.
- **Provider swap is configuration:** the Day 5 provider interface makes Bedrock or Azure OpenAI a setting.

## Advanced tasks

- Host the MCP server and the billing agent on Amazon Bedrock AgentCore Runtime (Day 18).
- Host the LangGraph agent on Microsoft Foundry Agent Service hosted agents (Day 19). Confirm its status before each batch.

## Friday

- **Demo Day**, **Quiz 4** and the final assessment. See [capstone.md](capstone.md).
