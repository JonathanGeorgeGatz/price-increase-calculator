THE PRICE-INCREASE CALCULATOR
What a price rise does to your profit, and how many customers
you can afford to lose before it backfires.
From "Build It With AI" - Episode 4.

---------------------------------------------------------------
TWO-MINUTE SETUP
---------------------------------------------------------------
1. Double-click Price_Increase_Calculator.html. It opens in your
   browser. Nothing to install, no account, no internet needed.
2. Fill in four numbers on the left:
   - HOW MANY customers, members, clients or accounts you have.
   - WHAT EACH ONE PAYS you in a month.
   - WHAT EACH ONE COSTS you in a month. This is the one people
     get wrong. Only count the costs that GO AWAY if that customer
     leaves: the staff hours spent on their work, their materials,
     their supplies. Not rent. Not insurance.
   - COSTS THAT DO NOT CHANGE, per month: rent, insurance,
     salaried staff, software, vehicles.
3. Read the table. Every rise from 3% to 20%, side by side.
4. Move the two sliders: the rise you are considering, and how
   many customers you honestly think you would lose.
5. Read the strip at the top. That is your answer.

Your file saves itself in this browser. "Backup" keeps a copy you
can move to another machine; "Restore" loads it back.

---------------------------------------------------------------
HOW THE MATHS WORKS (so you can trust it)
---------------------------------------------------------------
KEPT PER CUSTOMER is what one customer leaves in your pocket in a
month: what they pay minus what they cost. Accountants call it
contribution margin. It is the only number that matters here.

PROFIT TODAY is (how many customers x kept per customer) minus
your fixed costs.

When you raise the price by some percent, "kept per customer" goes
up by the WHOLE amount of the rise, because your costs did not
change. Raise a $286 price by 10% and the customer pays $28.60
more - all $28.60 of which you keep.

CAN AFFORD TO LOSE is the number this tool exists for. It is the
point where the rise has bought you exactly nothing: lose that
many and you make the same profit you make today. Lose one more
and you are worse off than if you had never raised the price.

The arithmetic is: the rise, divided by the NEW kept-per-customer.

That word NEW is the whole thing, and it is where our first
version was wrong. Every customer who walks out takes the NEW
amount with them, not the old one. Dividing by the old amount
tells you that you can afford to lose far more people than you
actually can - and it errs in the dangerous direction, which is
the worst possible way for a number to be wrong.

Worked example, straight from the sample data:
  214 members, $286 a month each, $171 of cost each,
  $18,400 of fixed cost. Profit today: $6,210 a month.
  Raise 10%: the price becomes $314.60, and you now keep $143.60.
  Break-even churn = $28.60 / $143.60 = 19.92% = 42 members.
  Lose 42 and you make $6,299.20 - a whisker ahead of today.
  Lose 43 and you make $6,155.60 - behind.
  Our first version said 53. Acting on 53 would have cost
  $1,490.40 a month, or $17,884.80 a year, while the screen
  said "break-even."

PRICES ARE DONE IN WHOLE CENTS, half up. $3,252.10 raised by 15%
is $3,739.915 in decimal but 3739.9149999... in binary, and two
correct pieces of software can disagree by a cent. A cent across a
thousand customers across twelve months is real money, so the
rounding rule is written down rather than left to chance.

IF A CUSTOMER STILL COSTS MORE THAN THEY PAY even after the rise,
the tool says "n/a" instead of printing a number. "How many can I
afford to lose" has no useful answer when losing them makes you
money. That is not a pricing problem; it is a costing problem.

---------------------------------------------------------------
THE LETTER
---------------------------------------------------------------
The letter fills itself in from your numbers and your date, and
gives you three ways to explain the rise.

Pick "Demand and availability" unless you have a good reason not
to. That is not a style preference. In a 2026 study run with a
real subscription business (Damavandi, Antia and Kopalle), the
framing that leaned on demand and limited availability left
customers roughly 30% less likely to leave. Explaining that your
own costs went up - which is what almost every price-increase
letter on the internet does - performed no better than giving
customers no explanation at all.

Give people real notice. Tell them the old price still applies
until the date. Invite a reply. A customer who argues with you is
a customer you still have.

---------------------------------------------------------------
WHAT IT DOES NOT DO - THE HONEST CORNER
---------------------------------------------------------------
- It does not know your customers. It tells you the line; it
  cannot tell you whether you will cross it. That is judgement,
  and it is still yours.
- It assumes your customers are roughly alike. If you have three
  accounts worth more than the other ninety, run those three
  separately - averages will lie to you.
- It does not model price elasticity, competitor response, or
  what happens to the customers who stay but buy less often.
- It does not connect to your accounting software. You type four
  numbers in. That is deliberate: no connection means no
  subscription, no permissions, and nothing to break when a
  vendor changes an API.
- It is not advice. It is arithmetic you can check, and you
  should.

PlanGuru, LivePlan, Jirav and the rest are real products with
real teams behind them. If you need full budgeting, consolidation
across entities, or a three-way forecast, buy one; they earn it.
If you are an owner who needs to know whether a 10% rise is worth
the risk, this file does that, for nothing, forever.

---------------------------------------------------------------
HOW IT WAS TESTED
---------------------------------------------------------------
- A second, completely independent implementation was written in
  Python using a different method: no break-even formula at all,
  just brute search over every possible number of lost customers
  plus numerical bisection for the exact percentage. Both were run
  across 196 scenarios - the sample business, ten differently
  shaped real businesses including zero-margin and loss-making
  ones, and sixty randomly generated ones. 15,092 individual
  values were compared. They agree on every one.
- 141 further checks then ran in a real browser with ALL network
  traffic blocked, including the exported CSV re-parsed and
  compared row by row against that independent reference.
- Zero console errors. Zero network requests. Turn your internet
  off and reload it - nothing changes.

The sample business, Halvard Pet Care, is fictional, and so is
every number in the sample data.
