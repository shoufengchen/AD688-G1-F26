# M02 Full-time-only cleaning: update the original research workbook in place.
# Preserves older pre-employment-filter tabs for audit (renames them PreFT).
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$bookpath=Join-Path $root 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if(!(Test-Path $bookpath)){throw 'Original research workbook not found'}
Copy-Item $bookpath (Join-Path $env:TEMP 'AD688_Evidence_Register_before_FullTime_Cleaning.xlsx') -Force
$employ=Get-Content (Join-Path $root 'outputs\step22_1_full_time_cleaning_metadata.json') -Raw|ConvertFrom-Json
$cohort=Get-Content (Join-Path $root 'outputs\step22_2_full_time_record_level_cohort_metadata.json') -Raw|ConvertFrom-Json
$qa=Get-Content (Join-Path $root 'outputs\step22_3_full_time_primary_data_qa_metadata.json') -Raw|ConvertFrom-Json
$cohortRows=Import-Csv (Join-Path $root 'outputs\step22_2_full_time_record_level_cohort_qa.csv')
$qaRows=Import-Csv (Join-Path $root 'outputs\step22_3_full_time_primary_data_qa.csv')
if($employ.full_time_eligible_source_records -ne 1980 -or $cohort.provisional_primary_candidate_postings -ne 28 -or $qa.provisional_primary_source_postings -ne 28){throw 'Current full-time aggregates mismatch'}
if((($cohortRows|Measure-Object posting_records -Sum).Sum) -ne 1980){throw 'Work-type-filtered source did not reconcile'}
function Add-Sheet {
 param($wb,[string]$name,[object[]]$headers,[object[]]$rows,[int[]]$widths)
 $previous=$null
 try{$previous=$wb.Worksheets.Item($name)}catch{}
 if($previous){$previous.Delete()}
 $ws=$wb.Worksheets.Add();$ws.Name=$name
 $nc=$headers.Count
 $i=1
 foreach($header in $headers){$ws.Cells.Item(1,$i).Value2=[string]$header;$i++}
 $row=2
 foreach($items in $rows){
    if($items.Count -ne $nc){throw "Column mismatch in $name row $row"}
    for($j=0;$j -lt $nc;$j++){
        $v=$items[$j]
        if($null -eq $v){$v=''}
        if($v -is [int] -or $v -is [long] -or $v -is [double]){$ws.Cells.Item($row,$j+1).Value2=[double]$v}
        else{$ws.Cells.Item($row,$j+1).Value2=[string]$v}
    }
    $row++
 }
 $lastrow=$row-1
 $r=$ws.Range($ws.Cells(1,1),$ws.Cells($lastrow,$nc))
 $r.VerticalAlignment=-4160;$r.WrapText=$true
 $h=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$nc))
 $h.Interior.Color=7031584;$h.Font.Bold=$true;$h.Font.Color=16777215;$h.RowHeight=30
 for($j=1;$j -le $nc;$j++){$ws.Columns.Item($j).ColumnWidth=$widths[$j-1]}
 if($lastrow -gt 1){$ws.Range($ws.Cells(2,1),$ws.Cells($lastrow,$nc)).RowHeight=43}
 $null=$r.AutoFilter()
 $ws.Activate();$null=$ws.Range('A2').Select();$wb.Application.ActiveWindow.FreezePanes=$true
 return $ws
}
# All counts here are source-derived values (no model estimates).
$summary=@(
 @('NAICS 513210 raw source postings', [int]$employ.industry_naics_513210_source_records,'Source job records, prior to original duplicate flag','outputs/step22_1_full_time_cleaning_metadata.json'),
 @('NAICS 513210 not flagged duplicate', [int]$employ.industry_not_duplicate_flagged_records,'Industry-coded source subset','outputs/step22_1_full_time_cleaning_metadata.json'),
 @('Strict Full-time retained', [int]$employ.full_time_eligible_source_records,'JOB_TYPES only Full-time, no contradictory title/evidence','outputs/step22_1_full_time_cleaning_metadata.json'),
 @('Excluded by Full-time rule', '', 'Formula: after duplicate marker minus strict Full-time retained','outputs/step22_1_full_time_cleaning_metadata.json'),
 @('Retention rate after work-type cleaning', '', 'Formula: Full-time divided by not-duplicate-flagged','outputs/step22_1_full_time_cleaning_metadata.json'),
 @('Provisional direct Product/Data Analytics', [int]$cohort.provisional_primary_candidate_postings,'NOT frozen; not unique vacancies','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('Provisional adjacent occupation candidates', [int]$cohort.provisional_adjacent_candidate_postings,'Sensitivity roles kept separate','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('Career duties: description missing',[int]$cohort.decision_posting_counts.unverified_missing_description,'No job-duty imputation','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('Career duties: insufficient evidence',[int]$cohort.decision_posting_counts.unverified_insufficient_duty_evidence,'Job text present but no defensible career fit','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('Reviewed career roles out of scope',[int]$cohort.decision_posting_counts.out_of_scope_reviewed,'Reviewed but not Product/Data Analytics','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('Other unreviewed title groups',[int]$cohort.decision_posting_counts.out_of_scope_unreviewed_title,'Outside selected direct career pathway','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('All Full-time career categories reconciled', '', 'Formula: categories above sum to retained Full-time population','outputs/step22_2_full_time_record_level_cohort_metadata.json'),
 @('Primary numeric USD annual salaries',[int]$qa.annual_unchanged_numeric_usd_records,'Original pay evidence and reposts still need QA','outputs/step22_3_full_time_primary_data_qa_metadata.json'),
 @('Primary without comparable USD annual salary', '', 'Formula: provisional primary minus USD annual salary records','outputs/step22_3_full_time_primary_data_qa_metadata.json'),
 @('Distinct exact employer-title-description signatures',[int]$qa.distinct_exact_company_title_body_signatures,'Signature count is not verified vacancies','outputs/step22_3_full_time_primary_data_qa_metadata.json'),
 @('Primary postings in repeated content groups',[int]$qa.postings_in_exact_repeated_content_signature_groups,'Potential repeated job ads; not verified as duplicate vacancies','outputs/step22_3_full_time_primary_data_qa_metadata.json'),
 @('Primary postings with min years experience',8,'MIN_YEARS_EXPERIENCE coverage, unknown is not zero years','outputs/step22_3_full_time_primary_data_qa.csv'),
 @('Full-time primary cohort frozen?','NO','Resolve pay, reposting and role-boundary QA first','docs/STEP22_STRICT_FULL_TIME_CLEANING.md')
)
$reasons=@(
 @('Other non-Full-time (contract/temporary/part-time/internship)',[int]$employ.work_type_decision_counts.non_full_time_type,'Explicit JOB_TYPES without Full-time'),
 @('Missing JOB_TYPES',[int]$employ.work_type_decision_counts.missing_work_type,'Not imputed as Full-time'),
 @('Mixed Full-time and another type',[int]$employ.work_type_decision_counts.mixed_full_time_and_other,'Excludes internships and contracts even if Full-time also shown'),
 @('Title clearly states fixed-term',[int]$employ.work_type_decision_counts.title_signals_non_permanent_role,'Conflicts with Full-time-only category'),
 @('Excluded total','', 'Formula: sum of all exclusion reasons')
)
$statuses=@(
 'primary_product_analytics',
 'primary_business_data_analytics',
 'primary_advanced_experimentation',
 'sensitivity_candidate',
 'unverified_missing_description',
 'unverified_insufficient_duty_evidence',
 'out_of_scope_reviewed',
 'out_of_scope_unreviewed_title'
)
$cRows=New-Object 'System.Collections.Generic.List[object]'
foreach($key in $statuses){
  $cRows.Add(@($key,[int]$cohort.decision_posting_counts.$key,'','Provisional exclusive category; full-time source records','outputs/step22_2_full_time_record_level_cohort_qa.csv'))
}
$primary=New-Object 'System.Collections.Generic.List[object]'
foreach($r in ($cohortRows|Where-Object {$_.provisional_record_group -like 'primary_*'})){
 $primary.Add(@($r.provisional_record_group,$r.source_title,$r.title_seniority_flag,[int]$r.posting_records,[int]$r.salary_numeric_usd,[int]$r.skills_nonempty,$r.review_evidence_source,'Full-time; provisional'))
}
if($primary.Count -ne 23){throw 'Expected 23 Full-time primary title values'}
$primaryQA=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $qaRows){
 $primaryQA.Add(@($r.provisional_primary_category,[int]$r.source_posting_records,[int]$r.numeric_usd_salary,[int]$r.annual_unchanged_numeric_usd,[int]$r.min_years_experience_nonempty,[int]$r.remote_type_present,'No salary average or unique vacancy claim'))
}
$excel=$null;$workbook=$null
try {
 $excel=New-Object -ComObject Excel.Application;$excel.Visible=$false;$excel.DisplayAlerts=$false
 $workbook=$excel.Workbooks.Open($bookpath)
 foreach($pair in @(
  @('M02 Cohort QA','M02 PreFT Cohort'),
  @('M02 Primary Preview','M02 PreFT Primary'),
  @('M02 Source QA','M02 PreFT Source'),
  @('M02 Reposting QA','M02 PreFT Reposts')
 )){
   $orig=$null;try{$orig=$workbook.Worksheets.Item($pair[0])}catch{}
   if($orig){$orig.Name=[string]$pair[1]}
 }
 $s=Add-Sheet $workbook 'M02 FT Summary' @('Current Full-time filter metric','Records / Status','Interpretation','Evidence file') $summary @(48,21,55,58)
 $s.Cells.Item(5,2).Formula='=B3-B4'
 $s.Cells.Item(6,2).Formula='=B4/B3'
 $s.Cells.Item(6,2).NumberFormat='0.0%'
 $s.Cells.Item(13,2).Formula='=SUM(B7:B12)'
 $s.Cells.Item(15,2).Formula='=B7-B14'
 $null=Add-Sheet $workbook 'M02 FT Exclusions' @('Excluded work type reason','Posting records','Reason / policy') $reasons @(54,19,59)
 $workbook.Worksheets.Item('M02 FT Exclusions').Cells.Item(6,2).Formula='=SUM(B2:B5)'
 $s=Add-Sheet $workbook 'M02 FT Cohort' @('Exclusive career disposition','Source posting records','Share of Full-time','Meaning','Source file') $cRows.ToArray() @(44,21,20,59,54)
 for($n=2;$n -le 9;$n++){$s.Cells.Item($n,3).Formula=('=B'+$n+"/'M02 FT Summary'!"+'$B$4');$s.Cells.Item($n,3).NumberFormat='0.0%'}
 $null=Add-Sheet $workbook 'M02 FT Primary' @('Current provisional cohort','Job title','Seniority flag','Postings','Numeric USD salary','Populated skills','Review source','Status') $primary.ToArray() @(37,53,28,15,22,19,23,24)
 $null=Add-Sheet $workbook 'M02 FT Source QA' @('Provisional primary group','Postings','USD numeric','Annual unchanged USD','Min years populated','Remote populated','Warning') $primaryQA.ToArray() @(47,15,18,26,24,23,58)
 # Avoid making the historical 36/95 entries appear current.
 $oldSummary=$workbook.Worksheets.Item('M02 Review Summary')
 for($n=2;$n -le $oldSummary.UsedRange.Rows.Count;$n++){
    $label=[string]$oldSummary.Cells.Item($n,1).Text
    if($label -eq 'Record-level provisional Primary candidate posts'){
        $oldSummary.Cells.Item($n,1).Value2='Historical BEFORE Full-time: primary candidates'
        $oldSummary.Cells.Item($n,3).Value2='Old 2825 source; new current 1980 source: see M02 FT Summary'
    }
    if($label -eq 'Record-level adjacent/sensitivity candidate posts'){
        $oldSummary.Cells.Item($n,1).Value2='Historical BEFORE Full-time: adjacent candidates'
        $oldSummary.Cells.Item($n,3).Value2='Old 2825 source; current 63: see M02 FT Summary'
    }
 }
 $issues=$workbook.Worksheets.Item('M02 Open Issues')
 for($n=2;$n -le $issues.UsedRange.Rows.Count;$n++){
    $id=[string]$issues.Cells.Item($n,1).Text
    if($id -eq 'O1' -or $id -eq 'O8'){
       $issues.Cells.Item($n,3).Value2='Current Full-time primary 28: verify reposting and original salary evidence'
       $issues.Cells.Item($n,4).Value2='8/28 in four repeated-content groups, 16/28 numeric USD annual; final cohort pending'
       $issues.Cells.Item($n,5).Value2='outputs/step22_3_full_time_primary_data_qa_metadata.json'
    }
 }
 $workbook.Save()
 foreach($n in @('M02 FT Summary','M02 FT Exclusions','M02 FT Cohort','M02 FT Primary','M02 FT Source QA','M02 PreFT Cohort','M02 PreFT Primary','Step04 Top10')){
  Write-Output ('VERIFIED_SHEET '+$n+' ROWS='+$workbook.Worksheets.Item($n).UsedRange.Rows.Count)
 }
 if($workbook.Worksheets.Item('M02 FT Summary').Cells.Item(13,2).Value2 -ne 1980){throw 'Cohort sum formula did not calculate to 1980'}
 if($workbook.Worksheets.Item('M02 FT Summary').Cells.Item(5,2).Value2 -ne 845){throw 'Excluded formula did not calculate to 845'}
 if($workbook.Worksheets.Item('M02 FT Primary').UsedRange.Rows.Count -ne 24){throw '23-title primary sheet incomplete'}
 Write-Output ('FULLTIME_EXCEL_VERIFIED=True BYTES='+((Get-Item $bookpath).Length))
} finally {
 if($workbook){$workbook.Close($false)}
 if($excel){$excel.Quit();[Runtime.Interopservices.Marshal]::ReleaseComObject($excel)|Out-Null}
}
