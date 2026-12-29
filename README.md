![Ankit Rawat · Rabongla, Sikkim. A radio beacon flashes above a valley of pines and a lit cabin.](ridge.gif)

<details>
<summary>Can you read the signal on the tower?</summary>

Watch the light at the tip. A short flash is a dot, a long one is a dash. The longest pause marks the start of a new loop.

`.-  -.  -.-  ..  -` spells **ANKIT**. [See how the beacon works](ridge.py)

</details>

I’m Ankit, a CS undergrad at **NIT Sikkim**. I build search and debugging tools in Python. My favorite bugs are the ones you can explain over a cup of tea.

### The case of the missing Friday

Registration runs through Friday. You wake up in India at 7 AM on Friday, open the form and see **Registration closed**.

<details>
<summary>Why did it close at 5:30 AM?</summary>

Mergio stored the deadline as midnight UTC at the **start** of Friday. That’s 5:30 AM in India. One date conversion cost applicants the last 18½ hours of the day.

[I fixed the deadline in Mergio #104](https://github.com/mergio-org/Mergio-26/pull/104).

</details>

### What I’m testing

**[DocTrace](https://github.com/Ankit-dmc/doctrace) · What do you get for an extra 289 ms?**

Across 188 cloud support queries, dense search found **35.5%** of relevant passages in the first five results. Hybrid search with reranking found **42.6%**. Median response time went from 21 ms to 310 ms. Both used only the latest message.

**[FaultLine](https://github.com/Ankit-dmc/faultline) · Can a local LLM find the broken service?**

I wrote a few rules to give the model a score to beat. Given the time of the fault, those rules picked the right service first in **72 of 90 incidents**. I’m still trying to beat them with a local model reading logs, metrics and traces.

### Small patches I like

- [Lattice Fluid Dynamics #266](https://github.com/MarcosAsh/Lattice_Fluid_Dynamics/pull/266) · Taught the OBJ loader that vertex `-1` means the last vertex in the list.
- [Mergio #107](https://github.com/mergio-org/Mergio-26/pull/107) · Approving a registration twice used to send two emails. Now it sends one.
- [testssl.sh #3241](https://github.com/testssl/testssl.sh/pull/3241) · One letter out, `timeount` → `timeout`.

---

[Merged pull requests](https://github.com/pulls?q=is%3Apr+author%3AAnkit-dmc+is%3Amerged) · [Kaggle notebooks](https://www.kaggle.com/dmcankit) · [Draw the mountains yourself](ridge.py)
