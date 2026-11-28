# M02 Step21.24 — update the EXISTING Excel master research register.
# Original Top10 and all previous M02 sheets are preserved; workbook is backed up.
$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$file=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if(!(Test-Path $file)){throw "Master workbook not found"}
Copy-Item $file (Join-Path $env:TEMP 'AD688_Register_before_Step21.24.xlsx') -Force

function Set-Tab {
 param($wb,[string]$name,[object[]]$headers,[object[]]$rows,[int[]]$widths)
 $existing=$null;try{$existing=$wb.Worksheets.Item($name)}catch{}
 if($existing){$existing.Delete()}
 $ws=$wb.Worksheets.Add();$ws.Name=$name
 $nr=[int]($rows.Count+1);$nc=$headers.Count
 $grid=[object[,]]::new($nr,$nc)
 for($col=0;$col -lt $nc;$col++){$grid[0,$col]=$headers[$col]}
 for($row=0;$row -lt $rows.Count;$row++){
   if($rows[$row].Count -ne $nc){throw "Invalid width for $name row $row"}
   for($col=0;$col -lt $nc;$col++){$grid[($row+1),$col]=$rows[$row][$col]}
 }
 $rect=$ws.Range($ws.Cells(1,1),$ws.Cells($nr,$nc));$rect.Value2=$grid
 $rect.VerticalAlignment=-4160;$rect.WrapText=$true
 $header=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$nc))
 $header.Interior.Color=7031584;$header.Font.Color=16777215;$header.Font.Bold=$true;$header.RowHeight=30
 for($col=1;$col -le $nc;$col++){$ws.Columns.Item($col).ColumnWidth=$widths[$col-1]}
 if($nr -gt 1){$ws.Range($ws.Cells(2,1),$ws.Cells($nr,$nc)).RowHeight=43}
 $null=$rect.AutoFilter();$ws.Activate();$null=$ws.Range('A2').Select();$wb.Application.ActiveWindow.FreezePanes=$true
 return $ws
}
$core=Import-Csv (Join-Path $repo 'outputs\step21_19_original_core_duty_summary.csv')
$r2=Import-Csv (Join-Path $repo 'outputs\step21_20_r2_review_summary.csv')
$r3=Import-Csv (Join-Path $repo 'outputs\step21_21_r3_review_summary.csv')
$cohort=Import-Csv (Join-Path $repo 'outputs\step21_23_record_level_cohort_qa.csv')
$meta=Get-Content (Join-Path $repo 'outputs\step21_23_record_level_cohort_metadata.json') -Raw|ConvertFrom-Json
if($core.Count -ne 25 -or ($r2.Count+$r3.Count) -ne 52){throw 'Audit title lists changed'}
if((($cohort|Measure-Object posting_records -Sum).Sum) -ne 2825){throw 'Cohort sum not 2825'}
if($meta.provisional_primary_candidate_postings -ne 36){throw 'Provisional primary count changed'}

$coreRows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $core){$coreRows.Add(@($r.job_title,[int]$r.original_title_matched_postings,[int]$r.descriptions_privately_reviewed,[int]$r.missing_descriptions_unverified,$r.described_postings_provisional_role_group,$r.paraphrased_duties_evidence,$r.scope_or_seniority_note))}
$reviewRows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $r2){$reviewRows.Add(@('R2',$r.job_title,[int]$r.source_postings,[int]$r.available_description_records,[int]$r.description_missing_unverified,$r.described_records_provisional_disposition,$r.paraphrased_duties_evidence))}
foreach($r in $r3){$reviewRows.Add(@('R3',$r.job_title,[int]$r.source_postings,[int]$r.available_description_records,[int]$r.description_missing_unverified,$r.described_records_provisional_disposition,$r.paraphrased_duties_evidence))}

$groups=@($cohort|Group-Object provisional_record_group)
$groupRows=New-Object 'System.Collections.Generic.List[object]'
foreach($group in $groups){
  $n=($group.Group|Measure-Object posting_records -Sum).Sum
  $salary=($group.Group|Measure-Object salary_numeric_usd -Sum).Sum
  $skills=($group.Group|Measure-Object skills_nonempty -Sum).Sum
  $remote=($group.Group|Measure-Object remote_type_present -Sum).Sum
  $described=($group.Group|Measure-Object readable_descriptions -Sum).Sum
  $groupRows.Add(@($group.Name,[int]$n,[int]$described,[int]$salary,[int]$skills,[int]$remote,'PROVISIONAL — record-level role description gate; not finalized vacancies'))
}
$primary=@($cohort|Where-Object {$_.provisional_record_group -like 'primary_*'})
$primaryRows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $primary){$primaryRows.Add(@($r.provisional_record_group,$r.source_title,$r.title_seniority_flag,[int]$r.posting_records,[int]$r.salary_numeric_usd,[int]$r.skills_nonempty,$r.review_evidence_source,'NOT FROZEN'))}

$commitRows=@(
 @('21.18','Update Analyst Recall + R1 in master Excel','2b6912f','13-sheet workbook verified'),
 @('21.19','Audit 41 originally core title matches by actual duties','971295e','29 descriptions: 13 product, 6 BI, 10 ML; 12 missing'),
 @('21.20','Review R2 adjacent Analyst postings','83f130b','25 postings, 20 described, 5 missing'),
 @('21.21','Review R3 other Analyst postings','e4bf956','40 postings, 35 described, 5 missing'),
 @('21.22','Review generic keyword false negatives','1905e2f','11 postings reviewed, none direct product analytics'),
 @('21.23','Run first record-level cohort filter','0d68cd7','2825 reconciled; primary 36 provisional, adjacent 95')
)
$xl=$null;$wb=$null
try{
 $xl=New-Object -ComObject Excel.Application
 $xl.Visible=$false;$xl.DisplayAlerts=$false
 $wb=$xl.Workbooks.Open($file)
 $null=Set-Tab $wb 'M02 Original Core QA' @('Source title','Original core postings','Text checked','No BODY','Observed role group','Duties evidence','Seniority and limits') $coreRows.ToArray() @(53,18,16,13,38,59,53)
 $null=Set-Tab $wb 'M02 R2-R3 QA' @('Queue','Source title','Postings','Text checked','No BODY','Observed occupation','Paraphrased duties') $reviewRows.ToArray() @(12,50,14,17,13,42,59)
 $null=Set-Tab $wb 'M02 Cohort QA' @('Exclusive provisional record group','Source posting records','Text checked','Numeric USD salary','Skills populated','Remote type populated','Source warning') $groupRows.ToArray() @(46,23,18,23,18,23,61)
 $null=Set-Tab $wb 'M02 Primary Preview' @('Provisional cohort','Source title','Title seniority','Postings','Numeric USD salary','Skills populated','Reviewer evidence','Status') $primaryRows.ToArray() @(40,55,31,14,19,18,22,17)
 $log=$wb.Worksheets.Item('M02 Git Commits')
 $tracker=$wb.Worksheets.Item('Step Tracker')
 foreach($row in $commitRows){
    $step=[string]$row[0];$sha=[string]$row[2]
    $known=$false
    for($i=2;$i -le $log.UsedRange.Rows.Count;$i++){if([string]$log.Cells.Item($i,1).Text -eq $step){$known=$true;break}}
    if(!$known){
      $n=$log.UsedRange.Rows.Count+1
      $log.Cells.Item($n,1).Value2=$step
      $log.Cells.Item($n,2).Value2=[string]$row[1]
      $log.Cells.Item($n,3).Value2=$sha
      $log.Cells.Item($n,4).Value2=('https://github.com/shoufengchen/AD688-G1-F26/commit/'+$sha)
      $log.Cells.Item($n,5).Value2=[string]$row[3]
      $log.Cells.Item($n,6).Value2='Pushed'
      $log.Rows.Item($n).RowHeight=41
    }
    $known=$false
    for($i=2;$i -le $tracker.UsedRange.Rows.Count;$i++){if([string]$tracker.Cells.Item($i,1).Text -eq $step){$known=$true;break}}
    if(!$known){
      $n=$tracker.UsedRange.Rows.Count+1
      $tracker.Cells.Item($n,1).Value2=$step
      $tracker.Cells.Item($n,2).Value2=[string]$row[1]
      $tracker.Cells.Item($n,3).Value2='Completed and pushed'
      $tracker.Cells.Item($n,4).Value2=('Commit '+$sha)
      $tracker.Cells.Item($n,5).Value2='Group 1'
      $tracker.Cells.Item($n,6).Value2=[string]$row[3]
    }
 }
 $overview=$wb.Worksheets.Item('M02 Review Summary')
 $extra=@(
  @('Record-level provisional Primary candidate posts','36','NOT finalized or unique vacancies','outputs/step21_23_record_level_cohort_metadata.json'),
  @('Record-level adjacent/sensitivity candidate posts','95','Separate heterogeneous occupations','outputs/step21_23_record_level_cohort_metadata.json'),
  @('Reviewed title records without BODY','54','Do not inherit another posting duty classification','outputs/step21_23_record_level_cohort_metadata.json'),
  @('Direct Product/BI candidate with numeric USD salary','16','Salary period/status not validated','outputs/step21_23_record_level_cohort_qa.csv'),
  @('Final cohort freeze','NO','Check repeated listings, false positives and salary normalization','docs/STEP21_23_RECORD_LEVEL_PROVISIONAL_COHORT.md')
 )
 $known=@{}
 for($i=2;$i -le $overview.UsedRange.Rows.Count;$i++){$known[[string]$overview.Cells.Item($i,1).Text]=$true}
 foreach($e in $extra){
  if(!$known.ContainsKey([string]$e[0])){
    $n=$overview.UsedRange.Rows.Count+1
    for($j=0;$j -lt 4;$j++){$overview.Cells.Item($n,$j+1).Value2=[string]$e[$j]}
    $overview.Rows.Item($n).RowHeight=45
  }
 }
 $issues=$wb.Worksheets.Item('M02 Open Issues')
 for($i=2;$i -le $issues.UsedRange.Rows.Count;$i++){
  if([string]$issues.Cells.Item($i,1).Text -eq 'O1'){
    $issues.Cells.Item($i,3).Value2='Audit duplicate vacancy/repost signals in 36 provisional primary candidates'
    $issues.Cells.Item($i,4).Value2='Title and body gates tested, but vacancy uniqueness and salary status not verified'
    $issues.Cells.Item($i,5).Value2='outputs/step21_23_record_level_cohort_qa.csv'
  }
 }
 $wb.Save()
 Write-Output ('SAVED_MASTER_XLSX='+$file+' BYTES='+((Get-Item $file).Length))
 foreach($name in @('Step04 Top10','Step05 Matches','M02 P1-P4 Decisions','M02 Original Core QA','M02 R2-R3 QA','M02 Cohort QA','M02 Primary Preview','M02 Git Commits')){
  Write-Output ('VERIFIED_SHEET '+$name+' ROWS='+$wb.Worksheets.Item($name).UsedRange.Rows.Count)
 }
 if($wb.Worksheets.Item('M02 Original Core QA').UsedRange.Rows.Count -ne 26){throw 'Original core tab incomplete'}
 if($wb.Worksheets.Item('M02 R2-R3 QA').UsedRange.Rows.Count -ne 53){throw 'R2/R3 tab incomplete'}
 if($wb.Worksheets.Item('M02 Cohort QA').UsedRange.Rows.Count -ne 11){throw 'Cohort summary incomplete'}
 if($wb.Worksheets.Item('M02 Git Commits').UsedRange.Rows.Count -lt 18){throw 'Commit log incomplete'}
 Write-Output 'EXCEL_VERIFIED=True'
}finally{
 if($wb){$wb.Close($false)}
 if($xl){$xl.Quit();[Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
