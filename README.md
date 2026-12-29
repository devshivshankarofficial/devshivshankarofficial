<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/morning.svg">
  <img width="100%" src="assets/station.svg" alt="Shiv Shankar Dev · Backend developer · Rust, Python and TypeScript. A black cat watches the train cross the city.">
</picture>

<p align="center">I build checkout systems in <strong>Rust</strong> and tools that catch SQL bugs in <strong>Python</strong>.</p>

<p align="center">
  <a href="https://github.com/devshivshankarofficial/quantum-cart"><img width="48%" alt="QuantumCart · A checkout backend built with Rust, Axum and PostgreSQL" src="assets/quantumcart.svg"></a>&nbsp;&nbsp;<a href="https://github.com/devshivshankarofficial/Counterrow"><img width="48%" alt="Counterrow · Find a small SQLite example where two queries disagree" src="assets/counterrow.svg"></a>
</p>

<details>
<summary><strong>SQL challenge</strong> &nbsp;·&nbsp; Two tickets, one payment</summary>

A passenger buys two train tickets in one order. The database has **two item rows** and **one captured payment of $49**. What revenue does this query report, in dollars?

```sql
SELECT p.order_id, SUM(p.cents) AS revenue_cents
FROM payments AS p
JOIN items AS i ON i.order_id = p.order_id
WHERE p.state = 'captured'
GROUP BY p.order_id;
```

<details>
<summary><strong>$49</strong></summary>

That's how much the passenger paid. Look at the rows **after** the join. How many times does that payment appear?

</details>

<details>
<summary><strong>$98</strong></summary>

**You caught the bug.** Both items match the same payment. The report adds it twice, even though the passenger paid only once.

<img width="100%" alt="A single $49 payment appears once for each of two items. Summing the joined rows gives $98." src="assets/join.svg">

Use [EXISTS](https://github.com/devshivshankarofficial/Counterrow/blob/main/examples/billing/before.sql) to check for an item without duplicating the payment, or [join distinct order IDs](https://github.com/devshivshankarofficial/Counterrow/blob/main/examples/billing/fixed.sql). [Counterrow](https://github.com/devshivshankarofficial/Counterrow) finds small examples like this and turns them into regression tests.

</details>

</details>

<a href="SKYLINE.md"><img width="100%" src="assets/skyline.svg" alt="My GitHub contribution skyline. Each tower is one week. Open the weekly breakdown."></a>

<p align="center"><a href="SKYLINE.md">Weekly totals</a> &nbsp; · &nbsp; <a href="https://github.com/devshivshankarofficial?tab=repositories">All repositories</a> &nbsp; · &nbsp; <a href="https://www.linkedin.com/in/shiv-shankar-dev/">LinkedIn</a></p>
