/* SAP S/4HANA Finance pilot: Cash Journal (1GO) and Direct Debit (19M). Redrawn from the process flows in the SAP Best Practices Content Library
   for SAP S/4HANA 2020. Step wording is as modelled; descriptions are kept short and do not add facts beyond the diagrams. */
const L = {
  GLA: 'General Ledger Accountant', CM: 'Cash Manager', ARA: 'Accounts Receivable Accountant', ARM: 'Accounts Receivable Manager',
  MDS: 'Master Data Specialist (Business Partner)', APA: 'Accounts Payable Accountant'
};
const N = (id, type, lane, col, row, label, d, ctl) => ({ id, type, lane, col, row, label, d: d || '', ctl: ctl || '' });
const F = (from, to, label) => ({ from, to, label: label || '' });
const SIG = '';
const SRC_PDF = 'https://paionintune.z6.web.core.windows.net/BP_OP_ENTPR/BP_OP_ENTPR_S4HANA2020_07_Content_Library_EN_DE.htm';
const PHASES = [
  { id: '10', name: '10 · Cash journal', note: 'Scope item 1GO' },
  { id: '20', name: '20 · Direct debit', note: 'Scope item 19M, SEPA direct debit end to end' }
];
const lin = (ids) => ids.slice(1).map((x, i) => F(ids[i], x));
const PROCESSES = [
{ id: '1GO-10', code: '1GO', phase: '10', name: 'Cash Journal', sig: '',
  overview: 'A General Ledger Accountant posts cash journal entries and then works in the cash journal.',
  start: ['Cash journal work begins'], end: ['Cash journal completed'], inputs: [], outputs: [], pre: [], who: [L.GLA], ok: ['Cash journal entries are posted'],
  lanes: [L.GLA],
  nodes: [N('s', 's', L.GLA, 0, 0, 'Cash journal work begins'), N('t1', 't', L.GLA, 1, 0, 'Post cash journal entries', 'Record the cash receipts and payments as journal entries.'), N('t2', 't', L.GLA, 2, 0, 'Cash journal', 'Work in the cash journal after the entries are posted.'), N('e', 'e', L.GLA, 3, 0, 'Cash journal completed')],
  flows: lin(['s', 't1', 't2', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 'e'] }] },

{ id: '19M-10', code: '19M-01', phase: '20', name: 'SEPA Direct Debit: Main', sig: '',
  overview: 'The end-to-end direct debit flow: prepare payments, prepare customer invoice payments, create pre-notifications, run the payment, review it, run cash operations and report on the invoices.',
  start: ['Customer invoices ready for direct debit'], end: ['Direct debit process completed'], inputs: ['Customer invoices'], outputs: [], pre: [], who: [L.ARA, L.CM, L.ARM], ok: ['Payments are collected and reviewed', 'Invoice management reporting is available'],
  lanes: [L.ARA, L.CM, L.ARM],
  nodes: [N('s', 's', L.ARA, 0, 0, 'Customer invoices ready'), N('t1', 't', L.ARA, 1, 0, 'Preparation of payments', 'Sub-process 19M-02.'), N('t2', 't', L.ARA, 2, 0, 'Customer invoice payment preparation', 'Sub-process 19M-03.'), N('t3', 't', L.ARA, 3, 0, 'Pre-notification creation', 'Sub-process 19M-04.'), N('t4', 't', L.ARA, 4, 0, 'Payment run', 'Sub-process 19M-05.'), N('t5', 't', L.ARA, 5, 0, 'Payment review', 'Sub-process 19M-06.'), N('t6', 't', L.CM, 6, 0, 'Cash operations (standard)', 'Business function block for cash operations, run by the Cash Manager.'), N('t7', 't', L.ARM, 7, 0, 'Invoice management reporting', 'Sub-process 19M-07.'), N('e', 'e', L.ARM, 8, 0, 'Direct debit completed')],
  flows: lin(['s', 't1', 't2', 't3', 't4', 't5', 't6', 't7', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 't3', 't4', 't5', 't6', 't7', 'e'] }] },

{ id: '19M-20', code: '19M-02', phase: '20', name: 'SEPA Direct Debit: Preparation of Payment', sig: '',
  overview: 'Customer master data is maintained where needed, and the direct debit mandate is created and printed.',
  start: ['Daily'], end: ['Customer master data maintained'], inputs: [], outputs: ['Direct debit mandate'], pre: [], who: [L.MDS, L.ARA], ok: ['Customer master data is maintained'],
  lanes: [L.MDS, L.ARA],
  nodes: [N('s', 's', L.MDS, 0, 0, 'Daily'), N('t1', 't', L.MDS, 1, 0, 'Maintain business partner (optional)', 'Update the business partner record when needed.'), N('t2', 't', L.ARA, 2, 0, 'Create and print direct debit mandate (optional)', 'Create the mandate and print it.'), N('e', 'e', L.ARA, 3, 0, 'Customer master data maintained')],
  flows: lin(['s', 't1', 't2', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 'e'] }] },

{ id: '19M-30', code: '19M-03', phase: '20', name: 'Direct Debit: Customer Invoice Payment Preparation', sig: '',
  overview: 'The accountant reviews customer line items, manages payment blocks and checks the customer balance.',
  start: ['Customer positions to be analyzed'], end: ['Customer positions analyzed'], inputs: [], outputs: [], pre: [], who: [L.ARA], ok: ['Customer positions are analyzed'],
  lanes: [L.ARA],
  nodes: [N('s', 's', L.ARA, 0, 0, 'Customer positions to be analyzed'), N('t1', 't', L.ARA, 1, 0, 'View customer line items'), N('t2', 't', L.ARA, 2, 0, 'Manage payment blocks'), N('t3', 't', L.ARA, 3, 0, 'Display customer balance'), N('e', 'e', L.ARA, 4, 0, 'Customer positions analyzed')],
  flows: lin(['s', 't1', 't2', 't3', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 't3', 'e'] }] },

{ id: '19M-40', code: '19M-04', phase: '20', name: 'SEPA Direct Debit: Pre-Notification Creation', sig: '',
  overview: 'A payment proposal for pre-notifications is scheduled and revised, the pre-notification is created, displayed and printed or e-mailed, and the mandate usage is checked.',
  start: ['Customer invoices to be collected'], end: ['Open invoices collected'], inputs: ['Customer invoices'], outputs: ['Direct debit pre-notification'], pre: [], who: [L.ARA], ok: ['Pre-notifications are created and sent'],
  lanes: [L.ARA],
  nodes: [N('s', 's', L.ARA, 0, 0, 'Customer invoices to be collected'), N('t1', 't', L.ARA, 1, 0, 'Schedule payment proposal for pre-notifications'), N('t2', 't', L.ARA, 2, 0, 'Revise payment proposal for pre-notifications'), N('t3', 't', L.ARA, 3, 0, 'Create direct debit pre-notification'), N('t4', 't', L.ARA, 4, 0, 'Display SEPA direct debit pre-notification'), N('t5', 't', L.ARA, 5, 0, 'Print or e-mail pre-notification'), N('t6', 't', L.ARA, 6, 0, 'Check usage of the SEPA mandate'), N('e', 'e', L.ARA, 7, 0, 'Open invoices collected')],
  flows: lin(['s', 't1', 't2', 't3', 't4', 't5', 't6', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 't3', 't4', 't5', 't6', 'e'] }] },

{ id: '19M-50', code: '19M-05', phase: '20', name: 'SEPA Direct Debit: Payment Run', sig: '',
  overview: 'The payment proposal is released, then a bank communication batch and the payment medium are created.',
  start: ['Daily'], end: ['Payment run scheduled'], inputs: [], outputs: ['Payment medium'], pre: [], who: [L.ARA], ok: ['Payment run is scheduled'],
  lanes: [L.ARA],
  nodes: [N('s', 's', L.ARA, 0, 0, 'Daily'), N('t1', 't', L.ARA, 1, 0, 'Release payment proposal'), N('t2', 't', L.ARA, 2, 0, 'Create BCM batch'), N('t3', 't', L.ARA, 3, 0, 'Create payment medium'), N('e', 'e', L.ARA, 4, 0, 'Payment run scheduled')],
  flows: lin(['s', 't1', 't2', 't3', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 't3', 'e'] }] },

{ id: '19M-60', code: '19M-06', phase: '20', name: 'SEPA Direct Debit: Payment Review', sig: '',
  overview: 'After payment is made, the payment list is viewed and the use of the SEPA mandate is reviewed.',
  start: ['After payment is made'], end: ['Payment reviewed'], inputs: [], outputs: [], pre: [], who: [L.APA, L.ARA], ok: ['Payment is reviewed'],
  lanes: [L.APA, L.ARA],
  nodes: [N('s', 's', L.APA, 0, 0, 'After payment is made'), N('t1', 't', L.APA, 1, 0, 'View payment list'), N('t2', 't', L.ARA, 2, 0, 'View usage of the SEPA mandate'), N('e', 'e', L.ARA, 3, 0, 'Payment reviewed')],
  flows: lin(['s', 't1', 't2', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 't2', 'e'] }] },

{ id: '19M-70', code: '19M-07', phase: '20', name: 'SEPA Direct Debit: Invoice Management Reporting', sig: '',
  overview: 'The accountant reviews overdue receivables.',
  start: ['Reporting starts'], end: ['Reporting completed'], inputs: [], outputs: [], pre: [], who: [L.ARA], ok: ['Overdue receivables are reviewed'],
  lanes: [L.ARA],
  nodes: [N('s', 's', L.ARA, 0, 0, 'Reporting starts'), N('t1', 't', L.ARA, 1, 0, 'Overdue receivables'), N('e', 'e', L.ARA, 2, 0, 'Reporting completed')],
  flows: lin(['s', 't1', 'e']), paths: [{ id: 'A', label: 'Main flow', ids: ['s', 't1', 'e'] }] }
];
const HANDOFFS = [['19M-10','19M-20'],['19M-20','19M-30'],['19M-30','19M-40'],['19M-40','19M-50'],['19M-50','19M-60'],['19M-60','19M-70']];
