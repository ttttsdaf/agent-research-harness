# On-demand engineering research and review

[中文方法](#中文方法) · [Research findings](../research/README.md)

## Research from the desired outcome

Use `web-researcher` for decision-relevant unknowns, especially drifting standards or high-rework choices with multiple production approaches. Give it the desired outcome, input and output shapes, hard constraints, acceptable failure modes and the validation target. Withhold unverified implementation drafts. Compare mature assets and resources, specialist toolchains and standards, and custom implementation wherever those can solve the same problem. An authoritative documentation index or industry catalog can reveal facets a keyword list misses.

Record the observation date, exact version or tier, primary source, the finding and its impact on the decision. Use practitioner reports to find real constraints and counterexamples, then verify decisive claims against the original evidence. Check scope, licensing and realistic use conditions before using a package or asset. End the search when additional sources no longer change the decision.

For a costly multi-approach choice, a short evidence brief and a fresh builder are an option. Carry forward constraints, chosen route, rejected alternatives with reasons, acceptance evidence and findings still in doubt. Routine tasks and strong-prior domains generally warrant a lighter single-session path. The measured costs and limits of context separation are in [Study 05](../research/05-goal-framing-and-implementation.md).

## Review adoption and verify the actual goal

Trace relevant research evidence through the decision, design or manifest, implementation and the user-visible result. Test whether a claimed environmental constraint or downgrade has an observed basis. Allow a proportional fallback when the evidence supports it. Check for unwired configuration fields, placeholder scripts and acceptance criteria exercised only by self-authored proxies.

Verification establishes conformance with a contract. Validation establishes that the actual output fits the intended use under representative conditions. Syntax can pass on a 3D prototype whose offline loader never consumes the asset manifest. Even a valid loader and manifest cannot demonstrate visual fidelity. Record the task's most relevant evidence and what remains untested. This principle runs when `independent-reviewer` is invoked and relevant records exist.

Keep high-value sources, decisions and conditions for reconsideration discoverable from a project's existing handoff entry. Use a disposable environment for dependency trials. After a Windows interpreter-inspection failure on a non-ASCII path, use a dedicated ASCII-path venv or explicit project-local installation target. Check the installation destination and test with the same interpreter before drawing conclusions. Directory isolation controls package placement, while security isolation also controls mounts, credentials, network and host access.

## 中文方法

开放选型或遇到时效性规范时，给 `web-researcher` 提供业务目标、输入输出、硬约束与验收条件。先从问题出发，再并列检索成熟资源与资产、专业工具链和标准、自研实现。借用官方资料目录或行业生态索引补齐完整维度。每个能改变决策的结论注明原件、观察时间、版本、适用条件和不确定性。

高返工、多范式的任务可把目标独立研究与新上下文实施连起来，交接简报保留主要证据、取舍理由、硬约束、验收项和未决风险。常规小改和高先验领域可沿用单会话。分步收益目前无法与上下文卫生和额外算力拆开，[实测成本与限制](../research/05-goal-framing-and-implementation.md)。

调用 `independent-reviewer` 时，核对研究发现是否进入决策、设计契约是否接入代码、降级理由是否经实测支持。Verification 核验实现符合性，Validation 核验实际使用目标。应尽量用代表性输入和真实路径复验。长期项目只在现有交接入口补上关键取舍及重审条件。试装依赖使用隔离环境。遇到 Windows 非 ASCII 路径下的解释器检查错误时可换 ASCII 路径的专用 venv 或显式的项目局部安装目标，并核对安装位置。依赖隔离和安全沙箱各自承担不同职责。

[决策记录 MADR](https://adr.github.io/madr/) · [Bates 的探索式检索](https://pages.gseis.ucla.edu/faculty/bates/berrypicking.html) · [可复查的检索报告 PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z)
