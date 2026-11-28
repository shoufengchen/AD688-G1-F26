# M02 Step21.26 — retain and update the existing master research Excel.
# Source: verified Step21.25 duplicate/pay/experience QA. Original sheets preserved.
$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
if(!(Test-Path $path)){throw 'Master XLSX absent'}
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step21_26.xlsx') -Force
$data=Import-Csv (Join-Path $repo 'outputs\step21_25_primary_candidate_data_qa.csv')
$meta=Get-Content (Join-Path $repo 'outputs\step21_25_primary_candidate_data_qa_metadata.json') -Raw | ConvertFrom-Json
if($data.Count -ne 5 -or $meta.provisional_primary_source_postings -ne 36){throw 'Source metadata changed'}
$metrics=@(
 @('Provisional primary source postings',[int]$meta.provisional_primary_source_postings,'Not confirmed vacancies'),
 @('Distinct employer name values',[int]$meta.distinct_employer_name_values,'Employer names are not unique entities'),
 @('Exact company-title-body signatures',[int]$meta.distinct_exact_company_title_body_signatures,'Content templates, not unique jobs'),
 @('Repeated content signature groups',[int]$meta.exact_repeated_content_signature_groups,'Identical normalized content'),
 @('Postings in repeated-content groups',[int]$meta.postings_in_exact_repeated_content_signature_groups,'Potential repeated publication; not proof of duplicate vacancy'),
 @('Numeric normalized USD salaries',[int]$meta.normalized_salary_numeric_usd_records,'Not yet a validated salary distribution'),
 @('Numeric USD salaries marked annual_unchanged',[int]$meta.annual_unchanged_numeric_usd_records,'Original extraction evidence still needs review'),
 @('Unknown salary period',[int]$meta.salary_normalization_status_counts.unknown_period,'Cannot compare as annual compensation'),
 @('Multiple/conflicting salary offers',[int]$meta.salary_normalization_status_counts.multiple_offers_or_conflicts,'Do not select arbitrary offer'),
 @('No supported salary',[int]$meta.salary_normalization_status_counts.no_supported_salary,'Salary data missing'),
 @('Min years experience present',13,'Uses MIN_YEARS_EXPERIENCE instead of unsupported required-min field'),
 @('Final primary cohort frozen?','NO','Reposting and salary evidence review remain open')
)

function New-DataSheet {
 param($wb,[string]$name,[object[]]$headers,[object[]]$rows,[int[]]$widths)
 $exists=$null;try{$exists=$wb.Worksheets.Item($name)}catch{}
 if($exists){$exists.Delete()}
 $ws=$wb.Worksheets.Add();$ws.Name=$name
 $nr=[int]($rows.Count+1);$nc=$headers.Count
 $matrix=[object[,]]::new($nr,$nc)
 for($j=0;$j -lt $nc;$j++){$matrix[0,$j]=$headers[$j]}
 for($i=0;$i -lt $rows.Count;$i++){
   if($rows[$i].Count -ne $nc){throw "Column count error $name $i"}
   for($j=0;$j -lt $nc;$j++){$matrix[($i+1),$j]=$rows[$i][$j]}
 }
 $range=$ws.Range($ws.Cells(1,1),$ws.Cells($nr,$nc));$range.Value2=$matrix
 $range.WrapText=$true;$range.VerticalAlignment=-4160
 $h=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$nc))
 $h.Interior.Color=7031584;$h.Font.Color=16777215;$h.Font.Bold=$true;$h.RowHeight=31
 for($j=1;$j -le $nc;$j++){$ws.Columns.Item($j).ColumnWidth=$widths[$j-1]}
 if($nr -gt 1){$ws.Range($ws.Cells(2,1),$ws.Cells($nr,$nc)).RowHeight=48}
 $null=$range.AutoFilter()
 $ws.Activate();$null=$ws.Range('A2').Select();$wb.Application.ActiveWindow.FreezePanes=$true
 return $ws
}
$matrixRows=New-Object 'System.Collections.Generic.List[object]'
foreach($r in $data){
 $matrixRows.Add(@($r.provisional_primary_category,[int]$r.source_posting_records,[int]$r.numeric_usd_salary,[int]$r.annual_unchanged_numeric_usd,
                 [int]$r.min_years_experience_nonempty,[int]$r.experience_required_nonempty,[int]$r.required_experience_min_years_nonempty,
                 [int]$r.remote_type_present,'NOT FROZEN'))
}
$commitHistory=@(
 @('21.24','Update master Excel with role-level cohort preview','9f0d21d','Retained all earlier worksheets; 2825 cohort and 36 provisional primary'),
 @('21.25','Verify source-level repeats, salaries and experience','346edc9','5 exact repeat signatures, 16 USD-annual, alternate years field')
)
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application
 $xl.DisplayAlerts=$false;$xl.Visible=$false
 $book=$xl.Workbooks.Open($path)
 $null=New-DataSheet $book 'M02 Source QA' @('Primary subset','Source postings','Numeric USD','Annual-unchanged USD','Min years populated','Experience text populated','Required min populated','Remote populated','Status') $matrixRows.ToArray() @(46,17,15,23,23,22,22,18,22)
 $null=New-DataSheet $book 'M02 Reposting QA' @('QA metric','Count / Status','Interpretation and limitation') $metrics @(47,25,77)
 $log=$book.Worksheets.Item('M02 Git Commits')
 $track=$book.Worksheets.Item('Step Tracker')
 foreach($e in $commitHistory){
   $step=[string]$e[0]
   $already=$false
   for($i=2;$i -le $log.UsedRange.Rows.Count;$i++){if([string]$log.Cells.Item($i,1).Text -eq $step){$already=$true;break}}
   if(!$already){
     $i=$log.UsedRange.Rows.Count+1
     $log.Cells.Item($i,1).Value2=$step;$log.Cells.Item($i,2).Value2=[string]$e[1]
     $log.Cells.Item($i,3).Value2=[string]$e[2]
     $log.Cells.Item($i,4).Value2=('https://github.com/shoufengchen/AD688-G1-F26/commit/'+[string]$e[2])
     $log.Cells.Item($i,5).Value2=[string]$e[3]
     $log.Cells.Item($i,6).Value2='Pushed'
     $log.Rows.Item($i).RowHeight=42
   }
   $already=$false
   for($i=2;$i -le $track.UsedRange.Rows.Count;$i++){if([string]$track.Cells.Item($i,1).Text -eq $step){$already=$true;break}}
   if(!$already){
     $i=$track.UsedRange.Rows.Count+1
     $track.Cells.Item($i,1).Value2=$step;$track.Cells.Item($i,2).Value2=[string]$e[1]
     $track.Cells.Item($i,3).Value2='Completed and pushed'
     $track.Cells.Item($i,4).Value2=('Commit '+[string]$e[2])
     $track.Cells.Item($i,5).Value2='Group 1'
     $track.Cells.Item($i,6).Value2=[string]$e[3]
   }
 }
 $issues=$book.Worksheets.Item('M02 Open Issues')
 $exists=$false
 for($i=2;$i -le $issues.UsedRange.Rows.Count;$i++){if([string]$issues.Cells.Item($i,1).Text -eq 'O8'){$exists=$true;break}}
 if(!$exists){
  $i=$issues.UsedRange.Rows.Count+1
  $issues.Cells.Item($i,1).Value2='O8'
  $issues.Cells.Item($i,2).Value2='HIGH'
  $issues.Cells.Item($i,3).Value2='Check duplicates and original salary evidence for preliminary 36 primary postings'
  $issues.Cells.Item($i,4).Value2='10 records share 5 identical ad-content signatures; annual USD coverage is only 16/36'
  $issues.Cells.Item($i,5).Value2='outputs/step21_25_primary_candidate_data_qa_metadata.json'
  $issues.Rows.Item($i).RowHeight=45
 }
 $book.Save()
 foreach($name in @('Step04 Top10','M02 P1-P4 Decisions','M02 Original Core QA','M02 Cohort QA','M02 Source QA','M02 Reposting QA','M02 Git Commits')){
   Write-Output ('SHEET '+$name+' ROWS='+$book.Worksheets.Item($name).UsedRange.Rows.Count)
 }
 if($book.Worksheets.Item('M02 Source QA').UsedRange.Rows.Count -ne 6){throw 'Source QA table incomplete'}
 if($book.Worksheets.Item('M02 Reposting QA').UsedRange.Rows.Count -ne 13){throw 'Reposting QA table incomplete'}
 Write-Output ('EXCEL_VERIFIED=True BYTES='+((Get-Item $path).Length))
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[Runtime.Interopservices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
