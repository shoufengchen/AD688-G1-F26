# Step 24 — append validated Full-time listing-link sensitivity to the existing
# team workbook using native Microsoft Excel, preserving all prior worksheets.
$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if(!(Test-Path $path)){throw "Missing master evidence register: $path"}
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step24.xlsx') -Force

$summary=Get-Content (Join-Path $repo 'outputs\step24_fulltime_link_level_summary.json') -Raw|ConvertFrom-Json
$links=@(Import-Csv (Join-Path $repo 'outputs\step24_fulltime_link_level_sensitivity.csv'))
$flags=@(Import-Csv (Join-Path $repo 'outputs\step24_fulltime_salary_experience_flags.csv'))
if($links.Count -ne 23 -or $flags.Count -ne 28){throw 'Source QA record count invalid'}
if((($links|Measure-Object -Property source_postings -Sum).Sum) -ne 28){throw 'Link posting count did not reconcile'}
if($summary.distinct_links_with_any_annual_usd_evidence -ne 15){throw 'Annual USD link count mismatch'}

function New-Tab {
  param($book,[string]$name,[object[]]$headers,[object[]]$data,[int[]]$widths)
  $old=$null;try{$old=$book.Worksheets.Item($name)}catch{}
  if($old){$old.Delete()}
  $s=$book.Worksheets.Add();$s.Name=$name
  $n=$headers.Count
  for($j=0;$j -lt $n;$j++){$s.Cells.Item(1,$j+1).Value2=[string]$headers[$j]}
  $row=2
  foreach($items in $data){
    if($items.Count -ne $n){throw "Tab $name row $row had $($items.Count) columns rather than $n"}
    for($j=0;$j -lt $n;$j++){
      if($null -eq $items[$j]){$v=''}else{$v=$items[$j]}
      if($v -is [int] -or $v -is [long] -or $v -is [double]){$s.Cells.Item($row,$j+1).Value2=[double]$v}
      else{$s.Cells.Item($row,$j+1).Value2=[string]$v}
    }
    $row++
  }
  $last=$row-1
  $range=$s.Range($s.Cells(1,1),$s.Cells($last,$n))
  $range.WrapText=$true;$range.VerticalAlignment=-4160
  $h=$s.Range($s.Cells(1,1),$s.Cells(1,$n))
  $h.Interior.Color=7031584;$h.Font.Bold=$true;$h.Font.Color=16777215;$h.RowHeight=32
  for($j=1;$j -le $n;$j++){$s.Columns.Item($j).ColumnWidth=$widths[$j-1]}
  if($last -ge 2){$s.Range($s.Cells(2,1),$s.Cells($last,$n)).RowHeight=42}
  $null=$range.AutoFilter()
  $s.Activate();$null=$s.Range('A2').Select();$book.Application.ActiveWindow.FreezePanes=$true
  return $s
}

$linkRows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $links){
 $linkRows.Add(@($x.canonical_link_ref,$x.employer,$x.job_title,
  [int]$x.source_postings,[int]$x.posted_dates_distinct,[int]$x.job_body_signatures_distinct,
  $x.source_audit_refs,$x.selected_latest_ref,$x.selected_latest_date,
  $x.latest_record_salary_status,[int]$x.annual_usd_records_on_same_link,
  $x.any_annual_usd_evidence,$x.annual_usd_amount_disagreement,
  [int]$x.source_years_positive_records,[int]$x.source_years_zero_unverified_records,
  $x.job_level,'NOT VERIFIED UNIQUE VACANCY'))
}

$flagRows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $flags){
 $flagRows.Add(@($x.audit_ref,$x.employer,$x.job_title,
     $x.salary_range_check,$x.salary_evidence_in_selected_status,
     $x.years_source_status,$x.explicit_years_in_required_context,
     $x.advanced_title_flag,'Do not assume zero years for missing or 0.0 extraction'))
}

$metrics=@(
 @('Full-time provisional primary posting records',28,'Record-level unit; provisional'),
 @('Canonical job-link groups',23,'Link-level sensitivity unit, not distinct vacancies'),
 @('Excess postings beyond one source record per link',5,'Formula = source postings - canonical URLs'),
 @('Links appearing multiple times',[int]$summary.canonical_links_with_more_than_one_posting,'Four reused URL groups'),
 @('Postings in those reused-link groups',[int]$summary.postings_on_reused_links,'Evidence of reposts / alternate extracts'),
 @('Numeric USD annual-unchanged posting records',16,'Structurally valid salary ranges; source extraction not yet certified'),
 @('Canonical URLs with any such annual salary',[int]$summary.distinct_links_with_any_annual_usd_evidence,'Any-evidence definition'),
 @('Most recent record per link with annual salary',[int]$summary.latest_posting_per_link_with_annual_usd_evidence,'Latest-dated sensitivity; salary completeness differs'),
 @('Links with differing annual USD amount values',[int]$summary.links_with_disagreeing_annual_usd_values,'No amount disagreement in current four repeat groups'),
 @('Positive years of experience extracted',3,'From MIN_YEARS_EXPERIENCE'),
 @('Extracted zero years — unverified zero requirement',5,'DO NOT classify as entry-level'),
 @('Minimum years missing',20,'Missing is not zero'),
 @('Records with explicit years in required-context fields',[int]$summary.records_with_explicit_years_in_required_field,'Separate from numeric extraction'),
 @('Advanced title markers',[int]$summary.advanced_title_status.advanced_title,'Senior / Staff / Lead / Principal / Founding'),
 @('Title seniority unknown',[int]$summary.advanced_title_status.not_determined_by_title,'NOT equivalent to entry-level'),
 @('Source state available',0,'No state-level map from these primary postings'),
 @('Final unique-vacancy cohort frozen?','NO','Reposts and compensation source evidence unresolved')
)

$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path)
 $null=New-Tab $book 'M02 Link Summary' @('Step24 verification metric','Value','Explanation / limitation') $metrics @(56,18,76)
 $null=New-Tab $book 'M02 URL Sensitivity' @('Link ref','Employer','Title','Source postings','Different dates','Different bodies','Source refs','Latest ref','Latest posted','Latest salary status','Annual salary rows','Any annual USD','Different annual values','Positive years rows','Zero unverified rows','Seniority','Status') $linkRows.ToArray() @(13,24,50,18,17,17,24,15,19,39,19,19,23,20,23,29,36)
 $null=New-Tab $book 'M02 Experience Evidence' @('Source ref','Employer','Title','Salary range check','Extraction status','Experience numeric classification','Required-context years','Title seniority','Critical note') $flagRows.ToArray() @(15,24,51,35,43,46,27,29,60)
 $tracker=$book.Worksheets.Item('Step Tracker')
 $found=$false
 for($j=2;$j -le $tracker.UsedRange.Rows.Count;$j++){
   if([string]$tracker.Cells.Item($j,1).Text -eq '24'){$found=$true;break}
 }
 if(!$found){
  $row=$tracker.UsedRange.Rows.Count+1
  $tracker.Cells.Item($row,1).Value2='24'
  $tracker.Cells.Item($row,2).Value2='Full-time listing-link, salary and experience sensitivity'
  $tracker.Cells.Item($row,3).Value2='Module executed; single Push'
  $tracker.Cells.Item($row,4).Value2='docs/STEP24_FULLTIME_LISTING_SENSITIVITY.md'
  $tracker.Cells.Item($row,5).Value2='Group 1'
  $tracker.Cells.Item($row,6).Value2='28 records / 23 links / 15 links with annual salary evidence'
  $tracker.Rows.Item($row).RowHeight=49
 }
 $book.Save()
 foreach($n in @('Step04 Top10','M02 FT Summary','M02 PreFT Cohort',
                   'M02 Link Summary','M02 URL Sensitivity','M02 Experience Evidence')){
  Write-Output ('VERIFIED_SHEET '+$n+' ROWS='+$book.Worksheets.Item($n).UsedRange.Rows.Count)
 }
 if($book.Worksheets.Item('M02 URL Sensitivity').UsedRange.Rows.Count -ne 24){throw 'Expected 23 URLs'}
 if($book.Worksheets.Item('M02 Experience Evidence').UsedRange.Rows.Count -ne 29){throw 'Expected 28 source records'}
 Write-Output ('MASTER_EXCEL_VERIFIED=True BYTES='+((Get-Item $path).Length))
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
