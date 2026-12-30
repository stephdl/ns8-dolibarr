# Modules guide

**English** · [Français](fr/modules-guide.md) · [Español](es/modules-guide.md) · [Italiano](it/modules-guide.md) · [Deutsch](de/modules-guide.md)

Dolibarr is built from modules. A fresh instance shows only the Users module and the base
tools. You turn on what you need in **Home > Setup > Modules/Applications**, one switch per
module. You can turn a module off later: its data stays in the database and comes back when
you turn it on again.

This guide lists the modules of Dolibarr 24, grouped by need, and says who they are for. It
ends with ready-made sets for common profiles. Start small. Two or three modules are enough
to begin, and each one adds menus that your users must learn.

## Modules the NS8 module manages

Leave these alone, the module sets them for you:

- **Scheduled jobs** (Cron) is always on. NS8 runs the due jobs every 5 minutes.
- **LDAP login** to the NS8 user domain. The LDAP settings are written again at each
  configuration, so a change made in Dolibarr is lost.
- **Email** goes through the cluster smarthost. Same rule: set it in NS8, not in Dolibarr.

## Customers and sales

| Module | What it does | For whom |
| --- | --- | --- |
| Third parties | Customers, prospects, vendors and their contacts. Almost every other module needs it. | Everyone |
| Commercial proposals | Quotes, sent as PDF, signed online by the customer. | Sales staff, freelancers |
| Sales orders | Orders confirmed by the customer, turned into invoices or shipments. | Shops, wholesalers |
| Contracts | Service contracts and recurring subscriptions, with their renewal dates. | Service companies, IT support |
| Interventions | Work reports for on-site jobs, signed by the customer. | Technicians, maintenance |
| Shipments | Delivery notes and shipping follow-up. | Shops, wholesalers |
| Tickets | Help desk: requests by mail or from a public page, assigned to an agent. | Support teams |
| Knowledge management | A base of answers to reuse in tickets. | Support teams |
| Partnerships | Follow partners or sponsors and their yearly fee. | Networks, associations |
| Margins | Margin on each quote, order and invoice. | Managers, sales staff |

## Billing and money

| Module | What it does | For whom |
| --- | --- | --- |
| Invoices | Customer invoices and credit notes, payments, reminders. | Everyone who sells |
| Banks and cash | Bank accounts, cash boxes, reconciliation with statements. | Accountants, managers |
| Taxes and special expenses | VAT, social and fiscal charges, dividends. | Accountants |
| Salaries | Record what is paid to each employee. It does not compute the payroll. | Accountants, HR |
| Loans | Loans and their repayment plan. | Accountants |
| Donations | Gifts received, with tax receipts. | Associations, foundations |
| Direct debit orders | SEPA direct debit files to collect customer invoices. | Subscriptions, associations |
| Credit transfer orders | SEPA transfer files to pay vendors or salaries. | Accountants |
| Simple accounting | Turnover and journals read from the invoices. No ledger. | Freelancers, small firms |
| Double entry accounting | Full ledger, balance, exports to other accounting software. | Accountants, firms with an in-house accountant |
| Fixed assets | Assets and their depreciation, linked to the ledger. | Accountants |
| Unalterable log | Chained, read-only log of sales events. Some countries require it for a cash register. | Shops with a cash register |
| Multicurrency | Prices and documents in other currencies. | Export, import |
| PayPal, Stripe | An online payment page for an invoice or an order. | Online sellers |

## Purchases

| Module | What it does | For whom |
| --- | --- | --- |
| Vendors | Purchase management: needed for the next four. | Buyers |
| Vendor price requests | Ask several vendors for a price before you buy. | Buyers |
| Purchase orders | Orders sent to vendors, with approval steps. | Buyers |
| Vendor invoices | Vendor bills and their payment. | Accountants |
| Receptions | Record what arrives against a purchase order. | Warehouse staff |
| Incoterms | Delivery terms on international documents. | Export, import |

## Products, stock and production

| Module | What it does | For whom |
| --- | --- | --- |
| Products | Catalog of goods with prices, weight and size. | Shops, wholesalers, makers |
| Services | Catalog of services with prices and duration. | Service companies, freelancers |
| Variants | Size, color and other versions of one product. | Clothing, retail |
| Stock | Warehouses, stock moves, inventory. | Shops, warehouses |
| Advanced stock transfer | Transfer sheets between warehouses. | Multi-site warehouses |
| Lots and serial numbers | Batches, serial numbers, expiry dates. | Food, health, electronics |
| Barcodes | Barcodes and QR codes on products and labels. | Shops, warehouses |
| Bills of materials | What a product is made of. | Makers, workshops |
| Manufacturing orders | Plan and follow production from a bill of materials. | Workshops, small factories |
| Workstations | Machines and work centers with their cost. | Workshops |

## Projects and time

| Module | What it does | For whom |
| --- | --- | --- |
| Projects | Projects and tasks, time spent, leads. Any quote or invoice can be linked to a project for a full view. | Project managers, agencies, consultants |
| Agenda | Events and meetings, and an automatic history of what happened on each record. | Everyone, mainly sales staff |
| Resources | Rooms, cars, devices booked for events. | Office managers |
| Event organization | Conferences: call for talks, attendee registration and fees. | Event organizers |

## People and HR

| Module | What it does | For whom |
| --- | --- | --- |
| Users and groups | Accounts, groups, permissions, org chart. NS8 creates the domain users. | Admins |
| Leave requests | Ask for leave, approve it, follow the balances. | Every employee, HR |
| Expense reports | Claims for travel and meals, approval, payment. | Every employee, accountants |
| HRM | Job positions, skills, yearly reviews and their comparison. | HR, managers |
| Recruitment | Job offers, candidates, interviews. | HR |
| Members | Members and their yearly fee, with a public sign-up form. | Associations, clubs |

Time sheets are part of the Projects module. Dolibarr does not compute the payroll: it records
what you paid.

## Documents and communication

| Module | What it does | For whom |
| --- | --- | --- |
| Documents (ECM) | Every generated or uploaded file, sorted by record, with share links. | Everyone |
| Mass emailing | Mail campaigns to customers, prospects or members. | Marketing, associations |
| Notifications | A mail sent when something happens, like a validated invoice. | Managers |
| Email collector | Reads a mailbox over IMAP and files the mails, or creates leads or tickets. | Support teams, sales staff |
| Polls | Date polls and surveys, like Doodle. | Everyone |
| Online booking | A public page to book an appointment. Still experimental. | Freelancers, consultants |
| Web portal | A public portal for members and partners. | Associations, networks |
| Websites | A small CMS. It needs its own web server setup, which this NS8 module does not provide. | Webmasters |
| Point of sale (TakePOS) | Touch screen cash register for shops, bars, restaurants. | Shops, restaurants |
| GDPR data policy | Anonymize or delete old contacts after a delay. | Data protection officers |

## Tools and connections

| Module | What it does | For whom |
| --- | --- | --- |
| Tags and categories | Sort customers, products or members by tags. | Everyone |
| Import and Export | Load data from a spreadsheet, export lists. | Admins, at the start |
| Workflow | Automatic steps, like an invoice created when an order is shipped. | Admins |
| REST API | Lets other software read and write Dolibarr data. | Developers, integrators |
| Webhooks | Calls another service when a record changes. | Developers, integrators |
| Click to dial | Call a contact from Dolibarr through your phone system, like NethVoice. | Sales staff, support |
| WebDAV | A WebDAV share for files. | Power users |
| Printing | One-click printing to a network printer. | Offices |
| Receipt printers | Ticket printers for the point of sale. | Shops |
| AI | AI help for writing texts, with an external AI service you choose. | Everyone, if allowed by your policy |
| Module builder | Build your own module without much code. | Developers |
| Debug bar, Logs | Technical logs. Turn them off in production. | Developers |

Modules marked experimental or in development are hidden by default. Show them with
**Setup > Other setup**, constant `MAIN_FEATURES_LEVEL` set to `1` or `2`. Use them on a test
instance first.

## Ready-made sets

Pick the line that looks like you, turn these modules on, then add more when a need shows up.

**Freelancer or consultant.** Third parties, Services, Commercial proposals, Invoices, Banks and
cash, Simple accounting, Projects, Agenda. Add Online booking to let customers take an
appointment.

**Small shop.** Third parties, Products, Stock, Invoices, Banks and cash, Point of sale,
Unalterable log, Barcodes. Add Vendors and Purchase orders to restock.

**Service company or IT support.** Third parties, Services, Commercial proposals, Contracts,
Interventions, Tickets, Knowledge management, Invoices, Projects, Agenda, Email collector.
Add Click to dial with NethVoice.

**Wholesaler or online seller.** Third parties, Products, Variants, Stock, Sales orders,
Shipments, Invoices, Vendors, Purchase orders, Receptions, Stripe or PayPal, Multicurrency.

**Workshop or small factory.** Products, Stock, Lots and serial numbers, Bills of materials,
Manufacturing orders, Workstations, Vendors, Purchase orders, Receptions, Sales orders.

**Association or club.** Members, Third parties, Donations, Invoices, Banks and cash, Direct
debit orders, Mass emailing, Agenda, Event organization, Polls, Web portal.

**HR for a small company.** Users and groups, Leave requests, Expense reports, HRM,
Recruitment, Salaries, Projects for time sheets.

**In-house accountant.** Invoices, Vendor invoices, Banks and cash, Taxes and special
expenses, Salaries, Loans, Fixed assets, Double entry accounting, Credit transfer orders.

## Learn more

The [Dolibarr wiki](https://wiki.dolibarr.org/index.php/Modules) has one page per module.
The [Dolistore](https://www.dolistore.com) sells extra modules. Put them in the `custom`
folder: it is kept by the backup and survives updates.
