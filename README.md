<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=24&duration=3000&pause=1000&color=7C3AED&center=true&vCenter=true&width=600&height=50&lines=Hi%2C+I'm+Prabhat+Ranjan;I+build+systems+that+stay+up%2C+scale%2C+and+think.;Rust+%E2%80%A2+Agentic+AI+%E2%80%A2+DevOps;Founding+Engineer+%40+Wiserstack" alt="Typing intro" />

<p>
<a href="https://prabhatranjan.pro"><img src="https://img.shields.io/badge/Portfolio-prabhatranjan.pro-7C3AED?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
<a href="https://prabhatranjan.pro/#ask-ai"><img src="https://img.shields.io/badge/Ask_my_AI-Talk_to_my_agent-0EA5E9?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Ask my AI" /></a>
</p>
<p>
<a href="https://linkedin.com/in/encoded-programmer"><img src="https://img.shields.io/badge/LinkedIn-encoded--programmer-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="https://x.com/binary_author"><img src="https://img.shields.io/badge/X-@binary__author-000000?style=for-the-badge&logo=x&logoColor=white" alt="X" /></a>
</p>
<p>
<img src="https://komarev.com/ghpvc/?username=prabhat0206&style=flat-square&color=7C3AED&label=Profile+views" alt="Profile views" />
<img src="https://img.shields.io/badge/Based_in-India-F97316?style=flat-square" alt="India" />
</p>

</div>

<h2 align="center">$ whoami</h2>

```yaml
name:      Prabhat Ranjan
role:      Founding Engineer @ Wiserstack  (Jan 2023 → now)
shape:     T-shaped — broad across the stack, deep in Backend, DevOps and AI agents
focus:     Agentic systems that ship to prod, Rust where latency and memory matter,
           infra that makes deploys boring
building:  Native Rust desktop agents · LangGraph / MCP tooling · CV + LLM pipelines
motto:     Automate everything. Optimize everywhere. Never stop learning.
```

<p align="center">
I don't treat AI as a chat box. I treat it as a <b>runtime</b>: agents with state, tools, approvals and observability, wired into real systems. Most of my day is spent at the seam between <b>LLMs, Rust and infrastructure</b>.
</p>

<h2 align="center">What I build</h2>

<table align="center">
<tr>
<td width="33%" valign="top" align="center"><h3>🧠 Agentic AI</h3></td>
<td width="33%" valign="top" align="center"><h3>🦀 Rust systems</h3></td>
<td width="33%" valign="top" align="center"><h3>⚙️ DevOps & backend</h3></td>
</tr>
<tr>
<td width="33%" valign="top">Stateful, multi-turn agents on <b>LangGraph / LangChain</b>, remote <b>MCP servers</b> with OAuth 2.0 PKCE, Gemini and OpenAI-compatible gateways, phone-side approval hooks for Claude / Codex / Cursor sessions.</td>
<td width="33%" valign="top">Native macOS daemons on <b>tokio + axum + rustls</b>, FFI into Mach / IOKit / CoreAudio, ONNX Runtime inference libraries, WebSocket servers, CloudWatch loggers. Small binaries, bounded memory, zero idle forks.</td>
<td width="33%" valign="top">Dockerized microservices on <b>AWS / GCP</b>, Nginx and Cloudflare Workers at the edge, Go clean-architecture APIs, Django and Express services, Postgres / Redis / MongoDB. Pipelines, observability, signed releases.</td>
</tr>
</table>

<h2 align="center">Featured builds</h2>

<table align="center">
<tr>
<th align="left">Project</th>
<th align="left">What it is</th>
<th align="center">Stack</th>
</tr>
<tr>
<td valign="top"><b><a href="https://github.com/prabhat0206/HyperDeck">HyperDeck</a></b><br/><img src="https://img.shields.io/github/stars/prabhat0206/HyperDeck?style=flat-square&color=7C3AED" alt="Stars" /></td>
<td valign="top">Native Rust rewrite of the PhoneBox macOS desktop agent. Wire-compatible across 167 HTTP / SSE / WebSocket / ADB routes. ~21 MB footprint, zero steady-state forks, under 1% idle CPU. Watches Claude / Codex / Cursor sessions and lets you approve from your phone. Ships via Homebrew cask.</td>
<td valign="top" align="center">Rust&nbsp;·&nbsp;tokio&nbsp;·&nbsp;axum<br/>macOS&nbsp;FFI&nbsp;·&nbsp;Tauri</td>
</tr>
<tr>
<td valign="top"><b><a href="https://github.com/prabhat0206/Heimdall">Heimdall</a></b><br/><img src="https://img.shields.io/github/stars/prabhat0206/Heimdall?style=flat-square&color=7C3AED" alt="Stars" /></td>
<td valign="top">Autonomous AI guardian for GitHub pull requests. LangGraph agents analyze diffs, run Discord discussions and automate handovers with stateful context and multi-turn reasoning.</td>
<td valign="top" align="center">LangGraph&nbsp;·&nbsp;LangChain<br/>TypeScript&nbsp;·&nbsp;Discord.js</td>
</tr>
<tr>
<td valign="top"><b><a href="https://github.com/prabhat0206/scrfd">scrfd</a></b><br/><img src="https://img.shields.io/github/stars/prabhat0206/scrfd?style=flat-square&color=7C3AED" alt="Stars" /><br/><img src="https://img.shields.io/crates/v/rusty_scrfd?style=flat-square&color=F97316" alt="Crate" /></td>
<td valign="top">High-performance Rust face detection on ONNX Runtime. Sync and async APIs, bounding boxes plus facial keypoints.</td>
<td valign="top" align="center">Rust&nbsp;·&nbsp;ONNX&nbsp;Runtime<br/>OpenCV</td>
</tr>
<tr>
<td valign="top"><b><a href="https://github.com/prabhat0206/RustWatchman">RustWatchman</a></b><br/><img src="https://img.shields.io/github/stars/prabhat0206/RustWatchman?style=flat-square&color=7C3AED" alt="Stars" /></td>
<td valign="top"><code>log</code>-compatible Rust logger that streams to Amazon CloudWatch via the AWS SDK.</td>
<td valign="top" align="center">Rust&nbsp;·&nbsp;AWS&nbsp;SDK</td>
</tr>
<tr>
<td valign="top"><b><a href="https://prabhatranjan.pro">prabhatranjan.pro</a></b><br/><img src="https://img.shields.io/badge/live-prabhatranjan.pro-7C3AED?style=flat-square" alt="Live" /></td>
<td valign="top">My portfolio, with an agent wired to my real projects, skills and history. Ask it anything, it answers from live data.</td>
<td valign="top" align="center">Next.js&nbsp;·&nbsp;LangGraph<br/>Gemini&nbsp;·&nbsp;MongoDB</td>
</tr>
</table>

<p align="center">
At <b>Wiserstack</b> I lead architecture for production computer-vision and LLM pipelines: face extraction and dedup services in Rust and Python, Gemini-backed data-entry agents, Tauri desktop tooling, and the Go / Node APIs and dashboards around them.
</p>

<h2 align="center">AI toolbelt</h2>

<p align="center">
<img src="https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langgraph&logoColor=white" alt="LangGraph" />
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white" alt="LangChain" />
<img src="https://img.shields.io/badge/Model_Context_Protocol-000000?style=for-the-badge&logo=modelcontextprotocol&logoColor=white" alt="MCP" />
<img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini" />
</p>
<p align="center">
<img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude" />
<img src="https://img.shields.io/badge/OpenAI_API-412991?style=for-the-badge" alt="OpenAI API" />
<img src="https://img.shields.io/badge/ONNX_Runtime-005CED?style=for-the-badge&logo=onnx&logoColor=white" alt="ONNX Runtime" />
<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
</p>

<h2 align="center">Core stack</h2>

<p align="center">
<img src="https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white" alt="Rust" />
<img src="https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white" alt="Go" />
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
<img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white" alt="Node.js" />
</p>
<p align="center">
<img src="https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
<img src="https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white" alt="Next.js" />
<img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React" />
<img src="https://img.shields.io/badge/React_Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React Native" />
<img src="https://img.shields.io/badge/Tauri-24C8D8?style=for-the-badge&logo=tauri&logoColor=white" alt="Tauri" />
<img src="https://img.shields.io/badge/Tailwind-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" alt="Tailwind" />
</p>
<p align="center">
<img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
<img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis" />
<img src="https://img.shields.io/badge/MongoDB-47A248?style=for-the-badge&logo=mongodb&logoColor=white" alt="MongoDB" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
<img src="https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx&logoColor=white" alt="Nginx" />
<img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux" />
</p>
<p align="center">
<img src="https://img.shields.io/badge/AWS-232F3E?style=for-the-badge" alt="AWS" />
<img src="https://img.shields.io/badge/Google_Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white" alt="Google Cloud" />
<img src="https://img.shields.io/badge/Cloudflare_Workers-F38020?style=for-the-badge&logo=cloudflareworkers&logoColor=white" alt="Cloudflare Workers" />
<img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions" />
<img src="https://img.shields.io/badge/Neovim-57A143?style=for-the-badge&logo=neovim&logoColor=white" alt="Neovim" />
</p>

<h2 align="center">Stats</h2>

<p align="center">
<img height="195" src="https://github-readme-stats.vercel.app/api?username=prabhat0206&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0e0d0c&title_color=7C3AED&icon_color=0EA5E9&card_width=437" alt="GitHub stats" />
<img height="195" src="https://github-readme-stats.vercel.app/api/top-langs/?username=prabhat0206&layout=compact&theme=tokyonight&hide_border=true&bg_color=0e0d0c&title_color=7C3AED&langs_count=8&card_width=437" alt="Top languages" />
</p>
<p align="center">
<img src="https://streak-stats.demolab.com?user=prabhat0206&theme=tokyonight&hide_border=true&background=0e0d0c&ring=7C3AED&fire=F97316&currStreakLabel=7C3AED&card_width=890" alt="GitHub streak" />
</p>
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/prabhat0206/prabhat0206/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/prabhat0206/prabhat0206/output/github-contribution-grid-snake.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/prabhat0206/prabhat0206/output/github-contribution-grid-snake.svg" />
</picture>
</p>

<h2 align="center">Let's build something reliable</h2>

<p align="center">Have a system that needs to scale, a pipeline that needs taming, or an agent idea? Send a note. I read everything.</p>

<p align="center">
<a href="https://prabhatranjan.pro/#contact"><img src="https://img.shields.io/badge/Contact-prabhatranjan.pro-7C3AED?style=for-the-badge&logo=maildotru&logoColor=white" alt="Contact" /></a>
<a href="mailto:encodedprogrammer@gmail.com"><img src="https://img.shields.io/badge/Email-encodedprogrammer@gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
<a href="https://dev.to/prabhat0206"><img src="https://img.shields.io/badge/dev.to-prabhat0206-0A0A0A?style=for-the-badge&logo=devdotto&logoColor=white" alt="dev.to" /></a>
</p>
<p align="center">
<a href="https://stackoverflow.com/users/13241047"><img src="https://img.shields.io/badge/Stack_Overflow-13241047-F58025?style=for-the-badge&logo=stackoverflow&logoColor=white" alt="Stack Overflow" /></a>
<a href="https://instagram.com/encoded_programmer"><img src="https://img.shields.io/badge/Instagram-encoded__programmer-E4405F?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram" /></a>
<a href="https://www.buymeacoffee.com/encoded"><img src="https://img.shields.io/badge/Buy_me_a_coffee-encoded-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=black" alt="Buy me a coffee" /></a>
</p>

<p align="center"><sub>Fun fact: I think problems are my best friends.</sub></p>
