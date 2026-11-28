$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step25.xlsx') -Force
$s=Get-Content (Join-Path $repo 'outputs\step25_source_evidence_summary.json') -Raw|ConvertFrom-Json
$flags=@(Import-Csv (Join-Path $repo 'outputs\step25_source_evidence_flags.csv'))
if($flags.Count -ne 28 -or $s.source_text_reconciled_records -ne 16){throw 'Step25 validation failed'}
function Add-Tab($book,$name,$headers,$rows,$widths) {
  $old=$null;try{$old=$book.Worksheets.Item($name)}catch{}
  if($old){$old.Delete()}
  $ws=$book.Worksheets.Add();$ws.Name=$name
  for($j=0;$j -lt $headers.Count;$j++){$ws.Cells.Item(1,$j+1).Value2=[string]$headers[$j]}
  $i=2
  foreach($row in $rows){
    for($j=0;$j -lt $headers.Count;$j++){
      $v=$row[$j]
      if($v -is [int] -or $v -is [double]){$ws.Cells.Item($i,$j+1).Value2=[double]$v}
      else{$ws.Cells.Item($i,$j+1).Value2=[string]$v}
    };$i++
  }
  $area=$ws.Range($ws.Cells(1,1),$ws.Cells($i-1,$headers.Count));$area.WrapText=$true;$area.VerticalAlignment=-4160
  $h=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$headers.Count));$h.Interior.Color=7031584;$h.Font.Bold=$true;$h.Font.Color=16777215;$h.RowHeight=32
  for($j=0;$j -lt $widths.Count;$j++){$ws.Columns.Item($j+1).ColumnWidth=$widths[$j]}
  $ws.Range($ws.Cells(2,1),$ws.Cells($i-1,$headers.Count)).RowHeight=38
  $null=$area.AutoFilter();$ws.Activate();$null=$ws.Range('A2').Select();$book.Application.ActiveWindow.FreezePanes=$true
}
$metrics=@(
 @('Direct posting records',28,'Fixed descriptive snapshot; not vacancies'),
 @('Canonical links',23,'Sensitivity denominator only'),
 @('Adjacent candidate records',63,'Separate; field-level QA pending'),
 @('Reconciled salary records',16,'Stored text, not live pay verification'),
 @('BODY text matches',4,'Direct advertisement text'),
 @('SALARIES text matches',12,'Structured text stored in dataset'),
 @('Any-evidence links',15,'Canonical-link sensitivity'),
 @('Latest-only links',14,'Latest record per canonical link'),
 @('General experience years identified',22,'Manual description review, conditional/preferred possible'),
 @('Stated years or lower bound >=3',19,'Not a uniform mandatory threshold'),
 @('General years not determined',6,'Do not impute zero'),
 @('Roblox and Strava records',17,'Employer concentration in direct scope'),
 @('Roblox and Strava salary records',13,'Pay concentration; not industry representative')
)
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $flags){$y='';if($x.experience_years_reviewed -ne ''){$y=[int]$x.experience_years_reviewed};$rows.Add(@($x.audit_ref,$x.employer,$x.category,$x.title,$x.salary_source_status,$y,$x.experience_context,$x.title_seniority))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path)
 $before=$book.Worksheets.Count
 Add-Tab $book 'M02 Source Match' @('Source ref','Employer','Career family','Title','Salary evidence','Reviewed years','Experience context','Title level') $rows.ToArray() @(14,23,35,49,38,15,38,30)
 Add-Tab $book 'M02 Scope Decision' @('Metric','Count','Interpretation') $metrics @(42,13,72)
 $tr=$book.Worksheets.Item('Step Tracker');$r=$tr.UsedRange.Rows.Count+1
 $tr.Cells.Item($r,1).Value2='25';$tr.Cells.Item($r,2).Value2='Stored salary-source and experience review; bounded descriptive scope'
 $tr.Cells.Item($r,3).Value2='Module executed';$tr.Cells.Item($r,4).Value2='docs/STEP25_STORED_SOURCE_AND_SCOPE.md';$tr.Cells.Item($r,5).Value2='Group 1'
 $tr.Cells.Item($r,6).Value2='28 direct / 63 adjacent / 23 links; 16 salary text matches / 22 experience evidence';$tr.Rows.Item($r).RowHeight=49
 if($book.Worksheets.Item('M02 Source Match').UsedRange.Rows.Count -ne 29){throw 'Expected 28 records'}
 if($book.Worksheets.Item('M02 Scope Decision').UsedRange.Rows.Count -ne 14){throw 'Expected 13 metrics'}
 $book.Save()
 Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' source flags=28 metrics=13')
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
