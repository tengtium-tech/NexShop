# Cloud views

Version 1.0 | December 2026 | Status: first version.

*Chapter 13 of [the story](README.md#read-it-as-a-story): where the store can run, and where it runs now.*

The keyboard was found, paid, delivered and sent back. None of the earlier chapters said where all of this runs, because the store does not depend on it. This last chapter does. Here each part gets a real product.

Each cloud has two pictures. The first shows the idea in a few boxes. The second shows the deployment in detail, with that cloud's own icons: every app, database and topic by itself. Both use only that cloud's own services. The section [What we deployed at zero cost](#what-we-deployed-at-zero-cost) says what was really deployed, and it ends with the same two pictures of [the store that is online now](#the-store-that-is-online-now).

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
| Brevo, Gmail, Mailjet | Emails to customers and alerts to staff. An administrator chooses one | Notifications |
| Twilio, Vonage, Semaphore, TextBee | Text messages for staff alerts. An administrator chooses one | Notifications |
| Groq, Cloudflare Workers AI | Answers in the AI chat. An administrator chooses one | Notifications |

The customer's browser also goes to Clerk and to the payment gateway directly, so NexShop never sees a customer's password or card number. A company can be used only after its test keys are set.

## Azure

![The store on Azure. Two websites on App Service send each request with a key to the gateway on App Service, which passes it to five services on App Service. The services use five Azure SQL databases, Service Bus, Key Vault and Application Insights. Outside the cloud are Clerk, the payment gateways, the shippers, and the email, text and AI services.](images/azure.png)

Eight containers run as eight apps. Each service keeps a connection to Service Bus open and receives its events there.

### Deployed on Azure

![The store as deployed on Azure, inside one resource group. One App Service plan holds eight container apps: the store site, the staff site, the gateway, Access, Ordering, Payments, Fulfillment and Notifications. Each service has its own database on one Azure SQL server. Service Bus has three topics, for payment, order and fulfillment events. Key Vault keeps the settings and secrets, and Application Insights the logs. GitHub Actions builds and deploys the images.](images/azure-deployed.png)

All eight apps share one App Service plan, so they also share its memory and processor. Each app reads the Key Vault with its own identity, so no password for the vault is stored anywhere. GitHub Actions builds the eight container images, keeps them at GitHub and points the apps at the new ones.

## Google Cloud

![The store on Google Cloud. Two websites, the gateway and five services run on Cloud Run. The services use five Cloud SQL databases, Pub/Sub, Secret Manager and Cloud Logging. Cloud Scheduler wakes them every hour. Outside the cloud are Clerk, the payment gateways, the shippers, and the email, text and AI services.](images/google.png)

Eight containers start when something calls them and stop when nobody does. Pub/Sub calls a service to deliver an event, so a stopped service starts by itself.

### Deployed on Google Cloud

![The store as deployed on Google Cloud, inside one project. Eight Cloud Run apps: the store site, the staff site, the gateway and the five services. Each service has its own database in Cloud SQL for PostgreSQL. Pub/Sub has topics for payment, order and fulfillment events, one for the hourly wake-up, and six dead-letter topics. Secret Manager, Cloud Logging, Cloud Scheduler and Artifact Registry support them. GitHub Actions deploys.](images/google-deployed.png)

Each service runs under its own account and can read only its own secret. Pub/Sub signs each call, and the service checks the signature before it accepts the event. An event that keeps failing moves to a dead-letter topic, one for each subscription.

## Amazon

![The store on Amazon. Two websites on CloudFront with S3 send each request with a key straight to five services on Lambda. The gateway on Lambda only wakes them. The services use five RDS databases, SNS, Parameter Store and CloudWatch. EventBridge Scheduler wakes them every hour. Outside the cloud are Clerk, the payment gateways, the shippers, and the email, text and AI services.](images/amazon.png)

CloudFront adds the key and sends each request straight to the right service. The gateway only wakes the services when a visitor arrives. A new Amazon account may run only ten function copies at once, and passing through the gateway would use two for every request.

With CloudFront there is no limit on how many requests one visitor can make. The store that is online now uses Cloudflare instead, which has one.

### Deployed on Amazon

![The store as deployed on Amazon. CloudFront serves the store site and the staff site, with the pages in an S3 bucket. Six Lambda functions: Access, Ordering, Payments, Fulfillment, Notifications and the gateway. Each service has its own database in RDS for PostgreSQL. SNS has four topics, for payment, order and fulfillment events and the hourly wake-up, and SQS has six dead-letter queues. Parameter Store, CloudWatch and EventBridge support them, and the same S3 bucket keeps the code. GitHub Actions deploys.](images/amazon-deployed.png)

One CloudFormation file describes the functions, topics, queues, logs and permissions, so the whole set can be created again the same way. Each function has its own role. SNS signs each call, and an event that keeps failing waits in an SQS queue for up to 14 days.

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

![The store that is online now. Two websites on Cloudflare Workers send each request with a key to five services on Amazon Lambda. The services use SNS, Parameter Store and CloudWatch on Amazon, and five PostgreSQL databases at Neon. Outside the cloud are Clerk, the payment gateways, the shippers, and the email, text and AI services.](images/online.png)

This is the same store in detail, exactly as it runs:

![The online store in detail. Cloudflare Workers serve the store site and the staff site. Six Lambda functions run on Amazon: Access, Ordering, Payments, Fulfillment, Notifications and the gateway. Each service has its own PostgreSQL database at Neon. Amazon also has four SNS topics, six SQS dead-letter queues, Parameter Store, CloudWatch, EventBridge and an S3 bucket for the code. GitHub Actions deploys to Cloudflare and Amazon. Outside are Clerk, the payment gateways, the shippers, and the email, text and AI services.](images/online-deployed.png)

A test payment shows how the parts work together. The browser sends the order to a Worker, which adds the gateway key and calls the Ordering function. The payment gateway reports the result to Payments, which saves it in its own Neon database together with the event. SNS then calls Ordering and Notifications. If one of them fails, SNS tries again, and after the last try the event waits in an SQS queue.

Gmail works only on the development computer. The online store sends its emails through the other two services.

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

This folder shows the big picture. The [business rules](../02-business/04-business-rules.md) say how the shop must work, and the [documentation index](../README.md) leads to everything else.

**Back to the start:** [the architecture and its chapters](README.md).
