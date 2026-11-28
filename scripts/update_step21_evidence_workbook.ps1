# M02 Step 21.15 — append completed M02 reviews to the existing team evidence register.
# Native Excel is used on the user's authorized Windows desktop.
# Re-running replaces ONLY the four Step21 worksheets; original six sheets stay unchanged.
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent $PSScriptRoot
$book = Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if (!(Test-Path $book)) { throw "Missing original workbook $book" }
$backup = Join-Path $env:TEMP 'AD688_Evidence_Register_before_Step21.xlsx'
Copy-Item $book $backup -Force

function New-Tab {
    param($Wb, [string]$Name, [object[]]$Headers, [object[]]$Rows, [int[]]$Widths)
    $ws = $Wb.Worksheets.Add()
    $ws.Name = $Name
    $rowCount = $Rows.Count + 1
    $colCount = $Headers.Count
    $matrix = [object[,]]::new($rowCount,$colCount)
    for ($c=0; $c -lt $colCount; $c++) { $matrix[0,$c]=$Headers[$c] }
    for ($r=0; $r -lt $Rows.Count; $r++) {
        if ($Rows[$r].Count -ne $colCount) {throw "Wrong columns in $Name row $r"}
        for ($c=0; $c -lt $colCount; $c++) { $matrix[($r+1),$c]=$Rows[$r][$c] }
    }
    $all=$ws.Range($ws.Cells(1,1),$ws.Cells($rowCount,$colCount))
    $all.Value2=$matrix
    $all.VerticalAlignment=-4160
    $all.WrapText=$true
    $header=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$colCount))
    $header.Interior.Color=7031584
    $header.Font.Color=16777215
    $header.Font.Bold=$true
    $header.RowHeight=29
    $header.WrapText=$true
    for ($i=1; $i -le $colCount; $i++) { $ws.Columns.Item($i).ColumnWidth = [Math]::Min(55,[Math]::Max(12,$Widths[$i-1])) }
    if ($rowCount -gt 1) {
        $body=$ws.Range($ws.Cells(2,1),$ws.Cells($rowCount,$colCount))
        $body.RowHeight=46
    }
    $ws.Range($ws.Cells(1,1),$ws.Cells($rowCount,$colCount)).AutoFilter() | Out-Null
    $ws.Activate()
    $ws.Range('A2').Select() | Out-Null
    $Wb.Application.ActiveWindow.FreezePanes=$true
    return $ws
}

$p1=Import-Csv (Join-Path $repo 'outputs\step21_8_p1_evidence_summary.csv')
$p2=Import-Csv (Join-Path $repo 'outputs\step21_9_p2_evidence_summary.csv')
$p3=Import-Csv (Join-Path $repo 'outputs\step21_10_p3_evidence_summary.csv')
$p4=Import-Csv (Join-Path $repo 'outputs\step21_11_p4_evidence_summary.csv')
$groups=@(@{Name='P1';Rows=$p1;Source='step21_8_p1_evidence_summary.csv'},
          @{Name='P2';Rows=$p2;Source='step21_9_p2_evidence_summary.csv'},
          @{Name='P3';Rows=$p3;Source='step21_10_p3_evidence_summary.csv'},
          @{Name='P4';Rows=$p4;Source='step21_11_p4_evidence_summary.csv'})
$roleRows = New-Object 'System.Collections.Generic.List[object]'
foreach($g in $groups){
    foreach($r in $g.Rows){
        $available = if ($null -ne $r.descriptions_available -and $r.descriptions_available -ne '') {$r.descriptions_available} else {$r.descriptions_reviewed_in_private}
        $roleRows.Add(@($g.Name,$r.job_title,[int]$r.posting_records,[int]$available,[int]$r.description_missing_unverified,$r.described_postings_provisional_disposition,$r.paraphrased_duties_evidence,$r.role_boundary_note,$g.Source))
    }
}
if ($roleRows.Count -ne 83){throw "Expected 83 reviewed titles; got $($roleRows.Count)"}
if ((($roleRows | ForEach-Object {$_[2]}|Measure-Object -Sum).Sum) -ne 123){throw 'Expected 123 review postings'}

$intern=Import-Csv (Join-Path $repo 'research\step21_13_internship_role_decisions.csv')
$ux=Import-Csv (Join-Path $repo 'research\step21_14_user_research_decisions.csv')
$fnRows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $intern){$fnRows.Add(@('Data Science internship',$r.job_title,[int]$r.postings_not_flagged_duplicate,[int]$r.description_available,$r.provisional_disposition,$r.paraphrased_duties_evidence,$r.career_eligibility_or_scope_note,'step21_13_internship_role_decisions.csv'))}
foreach($r in $ux){$fnRows.Add(@('Product/User research',$r.job_title,[int]$r.posting_records,[int]$r.descriptions_available,$r.reviewed_disposition,$r.paraphrased_duties_evidence,$r.role_boundary_note,'step21_14_user_research_decisions.csv'))}
if ($fnRows.Count -ne 15){throw 'Expected 15 false-negative title variants'}

$summary=@(
 @('Selected industry','NAICS 5132 / US 513210','Scope fixed','README.md'),
 @('Career pathway','Product & Data Analytics','Scope fixed','introduction.qmd'),
 @('NAICS 513210 not-flagged-duplicate postings',2825,'Dataset-coded subset, not full industry','outputs/step21_1_naics5132_title_inventory_metadata.json'),
 @('Original role core candidates',41,'Title-only, NOT frozen','outputs/step21_2_preliminary_title_classification_summary.json'),
 @('Original role review candidates',123,'P1/P2/P3/P4 audit now performed','outputs/step21_7_manual_review_queue.csv'),
 @('Original excluded roles',2661,'False-negative audit in progress','outputs/step21_12_excluded_keyword_audit.csv'),
 @('P1 records / described', '41 / 26','15 missing descriptions','outputs/step21_8_p1_evidence_metadata.json'),
 @('P2 records / described', '33 / 31','2 missing descriptions','outputs/step21_9_p2_evidence_metadata.json'),
 @('P3 records / described', '34 / 30','4 missing descriptions','outputs/step21_10_p3_evidence_summary_metadata.json'),
 @('P4 records / described', '15 / 7','8 missing descriptions','outputs/step21_11_p4_evidence_summary_metadata.json'),
 @('All review-group description records',94,'29 without descriptions','outputs/step21_7_manual_review_queue_summary.json'),
 @('Excluded keyword-flagged postings',209,'152 title variants; NOT all in-scope','outputs/step21_12_excluded_keyword_metadata.json'),
 @('Missed Data Science internships',6,'5 provisional product-analysis, 1 industrial ML','outputs/step21_13_internship_review_summary.json'),
 @('Product / User Research adjacent titles',12,'10 described, 2 missing; no direct core accepted','outputs/step21_14_user_research_summary.json'),
 @('Original core with numeric USD salary',29,'Before salary-period and extraction validation','outputs/step21_5_field_feasibility.csv'),
 @('Original core with populated skills',25,'Before skills dictionary normalization','outputs/step21_5_field_feasibility.csv'),
 @('Primary Career Cohort frozen?','NO','Do not claim final sample size','docs/STEP21_14_RESEARCH_BOUNDARY_REVIEW.md'),
 @('Next mandatory task','Review remaining excluded adjacent analysts','Then test record-level primary vs sensitivity rules','outputs/step21_12_excluded_keyword_audit.csv')
)

$commitList=@(
 @('21.7','Review priority queue','444800e','P1–P4 queue defined'),
 @('21.8','P1 Data Scientist description review','a022d29','41 records / 26 described'),
 @('21.9','P2 business and specialist analytics review','b43dad1','33 records / 31 described'),
 @('21.10','P3 managers versus advanced IC','70b81e8','34 records / 30 described'),
 @('21.11','P4 residual roles and missing text','0a8a9ec','15 records / 7 described'),
 @('21.12','Audit excluded titles for false negatives','8de84fa','209 keyword-flagged from 2661 excluded'),
 @('21.13','Verify six Data Science Intern postings','1964b3f','5 product analytics candidates / 1 ML engineering'),
 @('21.14','Audit Product/User Research boundary','3f9b4a7','12 records / 10 described')
)
$commitRows=@()
foreach($entry in $commitList){$commitRows+=,@($entry[0],$entry[1],$entry[2],('https://github.com/shoufengchen/AD688-G1-F26/commit/'+$entry[2]),$entry[3],'Pushed')}
$openItems=@(
 @('O1','HIGH','Review 73 excluded adjacent Analyst records','False-negative recall not complete','outputs/step21_12_excluded_keyword_audit.csv'),
 @('O2','HIGH','Inspect missing job descriptions','29 original review postings have no BODY text','outputs/step21_7_manual_review_queue_summary.json'),
 @('O3','HIGH','Record-level evidence on original 41 core','Provisional title match is not a job-duty guarantee','outputs/step21_3_description_signal_summary.json'),
 @('O4','HIGH','Freeze primary vs sensitivity cohort','Do not mix specialized finance/HR/marketing/UX tracks','research/step21_8_p1_review_decisions.csv'),
 @('O5','MEDIUM','Validate salary period and currency','Only 29/41 numeric USD core; not all may be annual salary','outputs/step21_5_field_feasibility.csv'),
 @('O6','MEDIUM','Check internship eligibility and deduplication','Three Notion Winter records not verified distinct openings','research/step21_13_internship_role_decisions.csv'),
 @('O7','MEDIUM','Find alternative experience fields','0/41 original core has structured min-year value','outputs/step21_5_field_feasibility.csv')
)

$xl=$null;$wb=$null
try {
    $xl=New-Object -ComObject Excel.Application
    $xl.Visible=$false;$xl.DisplayAlerts=$false
    $wb=$xl.Workbooks.Open($book)
    foreach($name in @('M02 Review Summary','M02 P1-P4 Decisions','M02 False Negatives','M02 Git Commits','M02 Open Issues')){
        $existing=$null
        try{$existing=$wb.Worksheets.Item($name)}catch{}
        if($existing){$existing.Delete()}
    }
    $null=New-Tab $wb 'M02 Review Summary' @('Measure','Value','Validation / status','Evidence file') $summary @(38,32,60,55)
    $null=New-Tab $wb 'M02 P1-P4 Decisions' @('Priority','Job title','Postings','Text checked','Missing text','Disposition (PROVISIONAL)','Paraphrased role evidence','Boundary / limitation','Data file') $roleRows.ToArray() @(12,48,13,14,16,34,55,55,39)
    $null=New-Tab $wb 'M02 False Negatives' @('Type','Job title','Postings','Text checked','Disposition (PROVISIONAL)','Paraphrased role evidence','Career/eligibility note','Source file') $fnRows.ToArray() @(24,48,14,15,35,55,52,42)
    $null=New-Tab $wb 'M02 Git Commits' @('Step','Completed unit','Commit SHA','Commit URL','Verified result','Status') $commitRows @(12,53,16,68,60,15)
    $null=New-Tab $wb 'M02 Open Issues' @('Item','Priority','Next action','Why it remains open','Evidence file') $openItems @(13,15,53,63,48)
    $tracker=$wb.Worksheets.Item('Step Tracker')
    $last=$tracker.UsedRange.Rows.Count
    $row=$last+1
    foreach($c in $commitList){
        $tracker.Cells.Item($row,1).Value2=[string]$c[0]
        $tracker.Cells.Item($row,2).Value2=[string]$c[1]
        $tracker.Cells.Item($row,3).Value2='Completed and pushed'
        $tracker.Cells.Item($row,4).Value2='Commit '+[string]$c[2]+'; '+[string]$c[3]
        $tracker.Cells.Item($row,5).Value2='Group 1'
        $tracker.Cells.Item($row,6).Value2='Tracked in M02 Git Commits / Review Summary'
        $row++
    }
    $wb.Save()
    Write-Output ('WORKBOOK_SAVED='+$book)
    Write-Output ('WORKBOOK_BYTES='+((Get-Item $book).Length))
    foreach($s in $wb.Worksheets){Write-Output ('SHEET '+$s.Name+' rows='+$s.UsedRange.Rows.Count)}
    if($wb.Worksheets.Item('M02 P1-P4 Decisions').UsedRange.Rows.Count -ne 84){throw '83-title sheet did not persist'}
    if($wb.Worksheets.Item('M02 False Negatives').UsedRange.Rows.Count -ne 16){throw '15-title false-negative sheet did not persist'}
    Write-Output 'EXCEL_VERIFIED=True'
} finally {
    if($wb){$wb.Close($false)}
    if($xl){$xl.Quit();[Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
