$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step29.xlsx') -Force
function Add-Tab($book,$name,$headers,$rows,$widths) {
 $old=$null;try{$old=$book.Worksheets.Item($name)}catch{}
 if($old){$old.Delete()}
 $ws=$book.Worksheets.Add();$ws.Name=$name
 for($j=0;$j -lt $headers.Count;$j++){$ws.Cells.Item(1,$j+1).Value2=[string]$headers[$j]}
 $i=2
 foreach($row in $rows){
   for($j=0;$j -lt $headers.Count;$j++){
    $v=$row[$j];if($v -is [int] -or $v -is [double]){$ws.Cells.Item($i,$j+1).Value2=[double]$v}else{$ws.Cells.Item($i,$j+1).Value2=[string]$v}
   };$i++
 }
 $range=$ws.Range($ws.Cells(1,1),$ws.Cells($i-1,$headers.Count));$range.WrapText=$true;$range.VerticalAlignment=-4160
 $h=$ws.Range($ws.Cells(1,1),$ws.Cells(1,$headers.Count));$h.Interior.Color=7031584;$h.Font.Bold=$true;$h.Font.Color=16777215;$h.RowHeight=32
 for($j=0;$j -lt $widths.Count;$j++){$ws.Columns.Item($j+1).ColumnWidth=$widths[$j]}
 $ws.Range($ws.Cells(2,1),$ws.Cells($i-1,$headers.Count)).RowHeight=30
 $null=$range.AutoFilter();$ws.Activate();$null=$ws.Range('A2').Select();$book.Application.ActiveWindow.FreezePanes=$true
}
$s=Get-Content (Join-Path $repo 'outputs/step29_expanded_qa_summary.json') -Raw|ConvertFrom-Json
$a=@(Import-Csv (Join-Path $repo 'outputs/step29_all_posting_qa.csv'))
$l=@(Import-Csv (Join-Path $repo 'outputs/step29_all_link_audit.csv'))
$t=@(Import-Csv (Join-Path $repo 'outputs/step29_repeat_text_groups.csv'))
if($a.Count -ne 91 -or $l.Count -ne 77 -or $t.Count -ne 7){throw 'Source replay counts mismatch'}
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$rows.Add(@($x.audit_ref,$x.cohort,$x.expanded_family,$x.employer,$x.title,$x.posted,$x.title_seniority,$x.structured_experience_status,$x.reviewed_years,$x.experience_context,$x.alternate_degree_years,$x.listing_type_note,$x.pay_source_status,[int]$x.link_present,[int]$x.repeat_link,[int]$x.repeat_text))}
$lr=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $l){$lr.Add(@($x.link_ref,[int]$x.records,$x.audit_refs,[int]$x.distinct_bodies,[int]$x.distinct_titles,[int]$x.distinct_employer_labels,[int]$x.distinct_dates,$x.latest_ref,[int]$x.salary_evidence_count,$x.salary_conflict,$x.latest_salary_eligible,$x.disposition))}
$trr=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $t){$trr.Add(@($x.group,[int]$x.records,$x.audit_refs,[int]$x.distinct_links,[int]$x.distinct_dates,$x.disposition))}
$sum=New-Object 'System.Collections.Generic.List[object]'
foreach($prop in $s.duplicate_audit.PSObject.Properties){$sum.Add(@('duplicate audit',$prop.Name,[int]$prop.Value,'91 source records'))}
foreach($k in @('Combined','Direct','Adjacent','Latest link')){
 $v=$s.cohorts.$k
 foreach($p in @('n','titles','employer_labels','manual_years_n','reviewed_years_ge3','skill_covered','link_present')){$sum.Add(@($k,$p,[int]$v.$p,'source records or sensitivity units'))}
 foreach($p in @('seniority','structured_experience','reviewed_experience','salary_source_status','posting_months')){
  foreach($prop in $v.$p.PSObject.Properties){$sum.Add(@($k,($p+': '+$prop.Name),[int]$prop.Value,'source records or sensitivity units'))}
 }
}
$pay=New-Object 'System.Collections.Generic.List[object]'
foreach($prop in $s.salary_sensitivity.PSObject.Properties){$v=$prop.Value;$pay.Add(@($prop.Name,[int]$v.n,[double]$v.median,[double]$v.mean))}
$sk=New-Object 'System.Collections.Generic.List[object]'
foreach($x in @(Import-Csv (Join-Path $repo 'outputs/step29_expanded_skill_sensitivity.csv'))){$sk.Add(@($x.competency,[int]$x.combined_count,[int]$x.combined_covered_n,[int]$x.latest_link_count,[int]$x.latest_link_covered_n,[int]$x.excluding_two_count,[int]$x.excluding_two_covered_n,[int]$x.excluding_two_all_n))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M03 91 Source QA' @('Audit ref','Cohort','Career family','Employer','Title','Posted','Title seniority','Structured experience','Reviewed years','Experience context','Alternative degree years','Listing note','Pay source status','Link present','Repeat link','Repeat text') $rows.ToArray() @(14,13,39,23,50,14,28,27,16,38,22,48,33,15,15,15)
 Add-Tab $book 'M03 77 Link QA' @('Link ref','Records','Audit refs','Distinct bodies','Distinct titles','Employer labels','Posted dates','Latest ref','Pay evidence count','Pay conflict','Latest pay eligible','Disposition') $lr.ToArray() @(14,14,45,18,18,20,17,15,20,16,20,38)
 Add-Tab $book 'M03 Repeat Text QA' @('Group','Records','Audit refs','Distinct links','Distinct dates','Disposition') $trr.ToArray() @(14,14,45,18,18,36)
 Add-Tab $book 'M03 Current QA Summary' @('Cohort / scope','Metric','Count','Unit') $sum.ToArray() @(25,52,15,39)
 Add-Tab $book 'M03 Skill Sensitivity 91' @('Competency','Combined count','Combined covered n','Latest link count','Latest link covered n','Excl two count','Excl two covered n','Excl two all n') $sk.ToArray() @(40,18,20,18,20,18,20,18)
 Add-Tab $book 'M03 Current Pay QA' @('Sensitivity unit','Eligible n','Median USD','Mean USD') $pay.ToArray() @(42,18,20,20)
 $book.Worksheets.Item('M03 Current Pay QA').Range('C2:D6').NumberFormat='#,##0.00'
 # Refresh the current expanded coverage row, while preserving old step sheets.
 $c=$book.Worksheets.Item('M03 Expanded Coverage');$found=$false
 for($j=2;$j -le $c.UsedRange.Rows.Count;$j++){
  if([string]$c.Cells.Item($j,1).Text -eq 'manual_experience_reviewed'){
   $c.Cells.Item($j,2).Value2=[double]72;$c.Cells.Item($j,3).Value2=[double]22;$c.Cells.Item($j,4).Value2=[double]50;$c.Cells.Item($j,5).Value2=[double]61;$found=$true;break
  }
 }
 if(!$found){throw 'Coverage row missing'}
 $tracker=$book.Worksheets.Item('Step Tracker');$r=0
 for($j=2;$j -le $tracker.UsedRange.Rows.Count;$j++){if([string]$tracker.Cells.Item($j,1).Text -eq '29'){$r=$j;break}}
 if($r -eq 0){$r=$tracker.UsedRange.Rows.Count+1}
 $tracker.Cells.Item($r,1).Value2='29';$tracker.Cells.Item($r,2).Value2='91-record retrospective source QA and scope synchronization'
 $tracker.Cells.Item($r,3).Value2='Validated on EC2';$tracker.Cells.Item($r,4).Value2='docs/STEP29_EXPANDED_SOURCE_QA.md';$tracker.Cells.Item($r,5).Value2='Group 1'
 $tracker.Cells.Item($r,6).Value2='91 source rows; 77 links; 72 experience; 57 salary; 59 advanced; prior subgroup evidence archived';$tracker.Rows.Item($r).RowHeight=49
 if($book.Worksheets.Item('M03 91 Source QA').UsedRange.Rows.Count -ne 92){throw 'Posting QA sheet row mismatch'}
 if($book.Worksheets.Item('M03 77 Link QA').UsedRange.Rows.Count -ne 78){throw 'Link QA sheet row mismatch'}
 $book.Save();Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' rows=91 links=77 coverage=72')
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
