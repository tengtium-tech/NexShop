# Contract input resolutions

Version 0.1 | October 2026 | Status: Confirmed under DEC-183, DEC-184, DEC-185 and DEC-186; the owner narrowed the UBL scope in DEC-219, so no field-level review is required before coding.

This page records how four contract inputs that were open were settled by the owner, and what each answer means for the contracts and the Planned cases. The canonical wording of each decision is in the [contract and lifecycle decisions](../02-business/contract-and-lifecycle-decisions.md). The [owner decision queue](../13-delivery/owner-decisions-needed.md) keeps the questions with their options.

## Exchange quote validity

An exchange quote is valid for fifteen minutes from issue (DEC-183, BR-070). After that the customer reviews a new quote. The review quote's lifetime is different from the already-decided replacement stock holds: a refreshed page never extends an existing stock hold or silently accepts changed terms.

Before acceptance the service rechecks the case revision, the inspection result, the same-product variant, the authoritative price and actual stock admission. After valid acceptance and admission, the accepted quote and its hold deadline are preserved, and the earlier review quote's clock does not shorten or restart the hold.

Contract effect: `valid_until` on the exchange quote is required and no longer nullable. An expired quote is refused with the existing "quote no longer valid" error, whose meaning now includes the expired validity. Planned case: TV-EXC-020.

## Delivery choice validity

A delivery choice is valid for ten minutes from issue, or until its source's own earlier expiry (DEC-184, BR-071). A test quote and a simulated quote keep their source label. A refresh or a change of source or rate requires a new review, and final confirmation checks the exact chosen service, rate, destination and source. An accepted order's charge is never changed, and an accepted order is never switched to a recovered provider quote.

Contract effect: the delivery quote already carried a validity timestamp, now described by this rule. The checkout review's delivery choice also carries it, and the choice validation result reports the validity and whether it has expired. Ordering may request quotes for a visitor as a scoped service caller (DEC-195). Planned cases: TV-SHP-026 and TV-SHP-028.

## Basket clearing after acceptance

The basket is cleared at recorded purchase readiness, including zero-total readiness, and only when it is still at the revision the order was prepared from (DEC-185, BR-072). Only the accepted purchase contribution is removed, once. If the basket changed, the current basket is left intact and the customer is shown that an earlier purchase completed, rather than guessing which newer intent to remove. A rejected or declined attempt preserves shopping intent. An uncertain purchase or clearing result is reconciled before a new clearing effect.

Contract effect: the release request now carries the basket revision the order was prepared from, and the result reports whether lines were cleared. Planned case: TV-ACC-055.

## UBL mapping review

DEC-144 remains the selected semantic-reference decision, and JSON exchange remains separate. The owner decided that the sixty-one field-level notes stay Proposed (DEC-186) and later narrowed the scope so that they are hints and need no review before coding (DEC-219). OPEN-016 is not closed by having an x-ubl note or a generated dictionary. Use the [local mapping review](ubl-mapping-review.md). The review does not assert standard conformance, change field meanings or select an external document-exchange workflow.

## Planned verification

The cases above check just before, at and after each chosen expiry without altering the independent stock and payment deadlines, and they exercise an unchanged basket, edits during payment, duplicate readiness and a lost clearing acknowledgment. For mapping, money, quantity, currency and source-record meaning are preserved through the agreed transformations once the review adopts them. No case has been executed.
