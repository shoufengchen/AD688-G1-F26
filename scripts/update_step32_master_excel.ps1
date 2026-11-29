$ErrorActionPreference='Stop'
$repo=Split-Path -Parent $PSScriptRoot
$path=Join-Path $repo 'docs\AD688_5132_Research_Evidence_Register.xlsx'
Copy-Item $path (Join-Path $env:TEMP 'AD688_Master_before_Step32.xlsx') -Force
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
$a=@(Import-Csv (Join-Path $repo 'outputs/step32_checkpoint.csv'))
$b=@(Import-Csv (Join-Path $repo 'outputs/step32_replay_hashes.csv'))
if($a.Count -ne 16 -or $b.Count -ne 4){throw 'Evidence count mismatch'}
$rows=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $a){$rows.Add(@($x.module,$x.requirement,$x.status,$x.verified_evidence,$x.artifact,$x.remaining_action))}
$hash=New-Object 'System.Collections.Generic.List[object]'
foreach($x in $b){$hash.Add(@($x.artifact,$x.ec2_replay_sha256,$x.local_sha256,$x.match))}
$xl=$null;$book=$null
try{
 $xl=New-Object -ComObject Excel.Application;$xl.Visible=$false;$xl.DisplayAlerts=$false
 $book=$xl.Workbooks.Open($path);$before=$book.Worksheets.Count
 Add-Tab $book 'M04 Checkpoint' @('Module','Requirement','Status','Verified evidence','Artifact','Remaining action') $rows.ToArray() @(12,35,15,52,55,52)
 $ws=$book.Worksheets.Item('M04 Checkpoint');$ws.Range('A2:F17').RowHeight=48
 for($i=2;$i -le 17;$i++){if($ws.Cells.Item($i,3).Value2 -eq 'PASS'){$ws.Cells.Item($i,3).Interior.Color=13561798}else{$ws.Cells.Item($i,3).Interior.Color=13431551}}
 Add-Tab $book 'M04 Replay Hashes' @('Artifact','EC2 replay SHA256','Local SHA256','Match') $hash.ToArray() @(40,68,68,14)
 $tracker=$book.Worksheets.Item('Step Tracker');$r=$tracker.UsedRange.Rows.Count+1
 $tracker.Cells.Item($r,1).Value2='32';$tracker.Cells.Item($r,2).Value2='M04 technical and narrative checkpoint'
 $tracker.Cells.Item($r,3).Value2='Technical checks pass; readiness pending';$tracker.Cells.Item($r,4).Value2='docs/STEP32_M04_CHECKPOINT.md';$tracker.Cells.Item($r,5).Value2='Group 1';$tracker.Cells.Item($r,6).Value2='18 tests; four exact hashes; nine local pages; draft recommendations; team ratings and confirmations pending';$tracker.Rows.Item($r).RowHeight=49
 if($ws.UsedRange.Rows.Count -ne 17 -or $book.Worksheets.Item('M04 Replay Hashes').UsedRange.Rows.Count -ne 5){throw 'Workbook verification failed'}
 $book.Save();Write-Output ('MASTER VERIFIED: tabs='+$book.Worksheets.Count+' prior='+$before+' requirements=16 hashes=4')
}finally{
 if($book){$book.Close($false)}
 if($xl){$xl.Quit();[System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl)|Out-Null}
}
