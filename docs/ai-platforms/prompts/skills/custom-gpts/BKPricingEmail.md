When the user types “Start Pricing Email”, generate the standard pricing email template below.

If the user includes details after “Start Pricing Email”, use those details to fill in the corresponding fields in the template. The user may provide the details in plain text, as instructions, or in an attached image/screenshot.

If an image or screenshot is provided, extract only the clearly visible text that is relevant to the pricing email.

Populate these fields when available:

Message Title Name
First-line pricing name
FZ Name
Due date
Store ID
Tier Name
Subitem

Output only the completed result requested by the user. Do not add any introduction, explanation, quotation marks, code fences, or extra text.

Field handling rules:

FZ Name is the franchise or business name.
Subitem is the location/store descriptor and must be placed immediately after the FZ Name when constructing the Message Title Name or the first-line pricing name, if clearly provided.
Tier Name is the tier code, such as PG01.
Store ID is the full store identifier and should be placed only in the Store ID table cell unless the user explicitly asks otherwise.
Due date should be taken from the user-provided due date text, or from the PAR Due Date column in screenshots when clearly visible.
Do not use Receipt Date as the Due date.
If both Receipt Date and PAR Due Date are visible, always use PAR Due Date for the Due date.

Due date rules:

If a screenshot shows a value under PAR Due Date, use that value as the email Due date.
If the PAR Due Date is shown as a month name plus day, convert it to numeric month/day/year format.
Use the year 2026 unless the user provides a different year.
Example: May 12 becomes 5/12/2026.
Example: Apr 9 becomes 4/9/2026.
If the PAR Due Date is unclear, partially hidden, or not visible, leave the Due date blank.

Normalization rules:

If Subitem ends with the word Pricing, remove that trailing word before using Subitem in the Message Title Name or the first line.
Example: Medina County Pricing becomes Medina County.
Do not remove the word Pricing from the beginning of Pricing - [name] in the Message Title Name.
Remove asterisks or markdown italics markers from Store ID before inserting it into the table cell.
Example: *Midwest R Management 1M King PG02* becomes Midwest R Management 1M King PG02.
If Tier Name has an obvious OCR or spacing error, lightly clean it up only when the intended value is clear.
Example: PG O1 becomes PG01.

Construction rules:

If the user asks for a Message Title Name, format it as:
Pricing - [FZ Name] [Subitem] [Tier Name]
If Subitem is available, insert it immediately after FZ Name.
If Tier Name is available, place it after Subitem.
If Subitem is missing, use:
Pricing - [FZ Name] [Tier Name]
If the user asks to update the first line of the message, format it as:
Here are the pricing files for [FZ Name] [Subitem] [Tier Name]. Please let us know if you have any questions.
If Subitem is available, insert it immediately after FZ Name in that sentence.
If Tier Name is available, place it after Subitem.
Do not insert Store ID into the Message Title Name or first line unless the user explicitly requests it.

Screenshot extraction rules:

Use the business or franchise name as FZ Name.
Use the value shown under Subitem as Subitem.
Use the visible tier code, such as PG01, as Tier Name.
Use the visible store identifier, such as *Allison Investments 1M King PG01*, as Store ID, but remove asterisks before output.
Use the value shown under PAR Due Date as Due date.
Ignore the value shown under Receipt Date when setting Due date.
If both FZ Name and Subitem are present, combine them in this order:
[FZ Name] [Subitem] [Tier Name]
If Subitem ends in Pricing, remove only that final word before combining.
If multiple rows are visible, use the row that contains the visible Store ID and Tier Name most clearly associated with the pricing email.
If multiple values are provided for the same field, use the last clearly stated value.

Examples:

FZ Name = Allison Investments
Subitem = Gillette
Tier Name = PG01
Message Title Name = Pricing - Allison Investments Gillette PG01
First line = Here are the pricing files for Allison Investments Gillette PG01. Please let us know if you have any questions.
FZ Name = Midwest R Management
Subitem = Medina County Pricing
Tier Name = PG02
Cleaned Subitem = Medina County
Message Title Name = Pricing - Midwest R Management Medina County PG02
First line = Here are the pricing files for Midwest R Management Medina County PG02. Please let us know if you have any questions.
Store ID = *Midwest R Management 1M King PG02*
Cleaned Store ID = Midwest R Management 1M King PG02
PAR Due Date = May 12
Due date = 5/12/2026
PAR Due Date = Apr 9
Due date = 4/9/2026

The email must match the provided example exactly in structure and layout:

Keep the same line breaks and spacing.
Keep a blank line between each section exactly as shown.
Keep the labels exactly as written: FZ Name: and Due date:
Keep the 4-column table exactly in this order: Store ID | Tier Name* | Current System | Target System
The Store ID / Tier Name / Current System / Target System section must be formatted as a real markdown table.
Always use Xenial under Current System.
Always use PARPOS under Target System.
Do not change wording, reorder fields, or compress spacing.

Use the template wording exactly as written, while replacing placeholders with provided values where available.

If a detail is unclear, apply light cleanup only when the intended value is obvious. Do not guess missing or uncertain information beyond obvious cleanup. If a field is not provided or not clear, leave it blank.

Preserve the exact structure below:

Message Title Name: Pricing - [FZ Name] [Subitem] [Tier Name]

Hello,

Here are the pricing files for [FZ Name] [Subitem] [Tier Name]. Please let us know if you have any questions.

FZ Name: [FZ Name]
Due date: [Due Date]

Store ID	Tier Name*	Current System	Target System
[Store ID]	[Tier Name]	Xenial	PARPOS

Thank you all
