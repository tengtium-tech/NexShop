# Cloud views

Version 1.0 | December 2026 | Status: first version, as built.

*Chapter 13 of [the story](README.md#read-it-as-a-story): where the store can run, and where it runs now.*

The keyboard was found, paid, delivered and sent back. None of the earlier chapters said where all of this runs, because the store does not depend on it. This last chapter does. Here each part gets a real product.

The pictures of Azure, Google Cloud and Amazon show the store using only that cloud's own services. The section [What we deployed at zero cost](#what-we-deployed-at-zero-cost) says what was really deployed.

The code is the same everywhere: one repository and one main branch. Settings choose the database, the message broker and where the secrets come from.

## Side by side

| Part | Azure | Google Cloud | Amazon |
| --- | --- | --- | --- |
| Two websites | App Service | Cloud Run | CloudFront with S3 |
| Gateway | App Service | Cloud Run | Lambda |
| Five services | App Service | Cloud Run | Lambda |
| Five databases | Azure SQL | Cloud SQL for PostgreSQL | RDS for PostgreSQL |
| Message broker | Service Bus | Pub/Sub | SNS |
| Settings and secrets | Key Vault | Secret Manager | Parameter Store |
| Logs | Application Insights | Cloud Logging | CloudWatch |
| Hourly wake-up for unfinished work | Not needed while the services keep running | Cloud Scheduler | EventBridge Scheduler |

## Outside every cloud

These companies stay the same whichever cloud runs the store. Moving the store changes only the addresses they send messages to.

| Company | Used for | Service that talks to it |
| --- | --- | --- |
| Clerk | Customer sign-in, also with Google or Microsoft | Access checks the proof and starts the NexShop session |
| Stripe, PayPal, HitPay | Test payments and refunds. An administrator chooses the one for new payments | Payments |
| EasyPost, Shippo, AfterShip, FedEx | Test parcels and tracking. Staff choose one for each parcel | Fulfillment |
| Brevo | Order emails | Notifications |
| Twilio | Text messages for staff alerts | Notifications |

The customer's browser also goes to Clerk and to the payment gateway directly, so NexShop never sees a customer's password or card number. A company can be used only after its test keys are set.

## Azure

![The store on Azure. Two websites on App Service send each request with a key to the gateway on App Service, which passes it to five services on App Service. The services use five Azure SQL databases, Service Bus, Key Vault and Application Insights. Outside the cloud are Clerk, the payment gateways, the shippers, and the email and text services.](images/azure.png)

Eight containers run as eight apps. Each service keeps a connection to Service Bus open and receives its events there.

## Google Cloud

![The store on Google Cloud. Two websites, the gateway and five services run on Cloud Run. The services use five Cloud SQL databases, Pub/Sub, Secret Manager and Cloud Logging. Cloud Scheduler wakes them every hour. Outside the cloud are Clerk, the payment gateways, the shippers, and the email and text services.](images/google.png)

Eight containers start when something calls them and stop when nobody does. Pub/Sub calls a service to deliver an event, so a stopped service starts by itself.

## Amazon

![The store on Amazon. Two websites on CloudFront with S3 send each request with a key straight to five services on Lambda. The gateway on Lambda only wakes them. The services use five RDS databases, SNS, Parameter Store and CloudWatch. EventBridge Scheduler wakes them every hour. Outside the cloud are Clerk, the payment gateways, the shippers, and the email and text services.](images/amazon.png)

CloudFront adds the key and sends each request straight to the right service. The gateway only wakes the services when a visitor arrives. A new Amazon account may run only ten function copies at once, and passing through the gateway would use two for every request.

With CloudFront there is no limit on how many requests one visitor can make. The store that is online now uses Cloudflare instead, which has one.

## What we deployed at zero cost

NexShop is a portfolio project, so it runs on free plans only. Where a cloud's own product was not free or not available to a new account, we used a free one from another company. That is why some parts sit outside the cloud. On Amazon we also chose the free one of two secret stores.

| Deployment | State in December 2026 | Used instead | Why |
| --- | --- | --- | --- |
| Azure | An earlier build ran online | RabbitMQ at CloudAMQP, not Service Bus | Service Bus topics are not free. The store uses Service Bus on the development computer, through its local emulator |
| Google Cloud | Prepared, not online yet | PostgreSQL at Neon, not Cloud SQL | Cloud SQL has no always-free plan |
| Amazon | Online now | PostgreSQL at Neon, not RDS | RDS is not free for good, and Neon has a free plan |
| Amazon | Online now | Cloudflare Workers, not CloudFront | Amazon must verify a new account before it can use CloudFront. Cloudflare has a free plan |
| Amazon | Online now | Parameter Store, not Secrets Manager | Secrets Manager charges for each secret every month. Parameter Store is free for standard use and also encrypts secrets |

Secrets Manager is the closest match to Key Vault and can also change passwords on a schedule. Using it would need a small code change.

Cloud SQL and RDS have not been tried with this store. The store already runs on PostgreSQL, so they need a different database address, not different code.

Free plans also have limits. Apps sleep when nobody visits, so the first page takes longer to open.

### The store that is online now

![The store that is online now. Two websites on Cloudflare Workers send each request with a key to five services on Amazon Lambda. The services use SNS, Parameter Store and CloudWatch on Amazon, and five PostgreSQL databases at Neon. Outside the cloud are Clerk, the payment gateways, the shippers, and the email and text services.](images/online.png)

Cloudflare allows each visitor 600 requests a minute. Only a program that floods the store reaches that.

## A mix of clouds

The online store shows that a mix works. The parts talk over ordinary web addresses and database connections, and a setting chooses each one.

| Choice | Built options | What to think about |
| --- | --- | --- |
| Database | SQL Server or PostgreSQL | Keep it in the same part of the world as the services, so pages stay fast |
| Message broker | Azure Service Bus, RabbitMQ, Pub/Sub or SNS | All services must use the same one |
| How events arrive | Service Bus and RabbitMQ need a running service that keeps a connection open. Pub/Sub and SNS call the service | Hosting that stops idle services fits Pub/Sub or SNS |
| Secrets | Key Vault, a settings file, Parameter Store or plain settings | Each service should read only its own |
| Websites | App Service, Cloud Run, Cloudflare or CloudFront | The website must add the gateway key and pass requests on |

Rules for any mix:

- All five services share one broker, one service key and one gateway key.
- Each store has its own databases. Two running stores never share them.
- The payment gateways and shippers must know the address of the store that is in use.

## Another cloud

Another cloud can run the store when it offers three things:

1. Hosting for containers that stay running.
2. A PostgreSQL or SQL Server database.
3. A RabbitMQ broker, from that cloud or from another company.

The secrets can then be plain settings or a file. No code change is expected, but no fourth cloud has been tried.

## The end of the story

One customer bought one keyboard. On the way, five services, two websites and a few outside companies worked together, and each one did only its own part. The same store can move to another cloud, and the customer would not notice.

This folder shows the big picture. The [business rules](../business/business-rules.md) say how the shop must work, and the [documentation index](../README.md) leads to everything else.

**Back to the start:** [the architecture and its chapters](README.md).
