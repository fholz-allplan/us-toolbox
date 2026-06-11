<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="8" Text="Main input">
            <Expander TextId="5" Text="Placemeent">
                <Node ID="affftetstedwtaaqywftfcdewcwxcuvs" />
                <Node ID="qpxavarycvxqtqwyxfebsdcwatrcaavw" />
            </Expander>
            <Expander TextId="26" Text="Joist rotation">
                <Node ID="sbrsdtubfyufttupacaqfdddwadfwqqd" />
                <Node ID="fcwcacrsqdxbtbyaxwfvepcqawbtrevy" />
            </Expander>
            <Expander TextId="27" Text="Joist spacining">
                <Node ID="xcwcuwwpvdwatbbaapcwafabqefebfxd" />
                <Node ID="fcauypsfeeautcpfbcydbbvtsytyftrw" />
            </Expander>
            <Expander TextId="6" Text="Flange">
                <Node ID="wcdfdsvqfpyatcwfxsuyrbsxxedxqvax" />
            </Expander>
            <Expander TextId="7" Text="Web">
                <Node ID="wycdquuyyyrutuvqyfvxpebarpewbqpr" />
                <Node ID="addstsyvdcvbtvseydttaxtvextewuby" />
                <Node ID="vdwpsdcfrcfatexvxqyywxyuxtrcycqu" />
            </Expander>
            <Expander TextId="11" Text="Bottom flange">
                <Node ID="appvpraxsvvbtpxtaarxdvdbxqbpqepa" />
                <Node ID="uafxraprqtuetyprxaurafqyvybyequd" />
            </Expander>
        </Tab>
        <Tab TextId="13" Text="Format props">
            <Expander TextId="12" Text="Format properties">
                <Node ID="qxefvpxfbeaytwdbaeybwacseyefcbfr" />
            </Expander>
        </Tab>
    </PropertyPalette>
    <Script>
        <Name>NodeScript.py</Name>
        <Title>NodeScript</Title>
        <Version>2.0.0</Version>
        <VSPlacementPointInput>False</VSPlacementPointInput>
        <VSMultiPlacement>False</VSMultiPlacement>
        <Interactor>True</Interactor>
        <ReadLastInput>True</ReadLastInput>
        <SubElements>Joist range.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurvesInput\NodeLine3DInput.pypsub</PyP>
        <Uuid>xdfceeaebfpbtatqbsdycrxpdbqrybsu</Uuid>
        <Name>Line3DInput</Name>
        <Enabled>True</Enabled>
        <ID>affftetstedwtaaqywftfcdewcwxcuvs</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Placement line 1" />
            <DefaultValue Name="Reset" Text="Placement line 1" />
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurvesInput\NodeLine3DInput.pypsub</PyP>
        <Uuid>xdfceeaebfpbtatqbsdycrxpdbqrybsu</Uuid>
        <Name>Line3DInput</Name>
        <Enabled>True</Enabled>
        <ID>qpxavarycvxqtqwyxfebsdcwatrcaavw</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Placement line 2" />
            <DefaultValue Name="Reset" Text="Placement line 2" />
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeRectangle3D.pypsub</PyP>
        <Uuid>yererxebararttwyxtfpvbdvqyyayypa</Uuid>
        <Name>Rectangle3D</Name>
        <Enabled>True</Enabled>
        <ID>wcdfdsvqfpyatcwfxsuyrbsxxedxqvax</ID>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint" Visible="false" />
            <DefaultValue Name="PlacementPoint.X" Visible="false" />
            <DefaultValue Name="PlacementPoint.Y" Visible="false" />
            <DefaultValue Name="PlacementPoint.Z" Visible="false" />
            <DefaultValue Name="Length" Text="Width">127.0</DefaultValue>
            <DefaultValue Name="Width" Text="Thickness">25.4</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition" Visible="false">1327</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition" Visible="false">1327</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>appvpraxsvvbtpxtaarxdvdbxqbpqepa</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Bottom cord holdback">914.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3DDeconstruct.pypsub</PyP>
        <Uuid>rqwfxusyfuaptvbcyyaqprvsqbffyaue</Uuid>
        <Name>Point3DDeconstruct</Name>
        <Enabled>True</Enabled>
        <ID>rcydcqufsbdxtpeybxqxsxurybvctctv</ID>
        <Constraints>
            <Constraint Name="Point">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line.StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3DDeconstruct.pypsub</PyP>
        <Uuid>rqwfxusyfuaptvbcyyaqprvsqbffyaue</Uuid>
        <Name>Point3DDeconstruct</Name>
        <Enabled>True</Enabled>
        <ID>puxrxbxpqxfstwxebxcpcdutadydcrfs</ID>
        <Constraints>
            <Constraint Name="Point">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>rdvtfrdyfrtqtywcbydeedepxyxccwap</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="StartPoint">Point3D(-137.7985183008, 163.8088820636, 0.0)</DefaultValue>
            <DefaultValue Name="EndPoint">Point3D(-137.7985183008, 6259.8088820636, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint.X">
                <Link NodeId="rcydcqufsbdxtpeybxqxsxurybvctctv" Name="X" />
            </Constraint>
            <Constraint Name="StartPoint.Y">
                <Link NodeId="rcydcqufsbdxtpeybxqxsxurybvctctv" Name="Y" />
            </Constraint>
            <Constraint Name="EndPoint.X">
                <Link NodeId="puxrxbxpqxfstwxebxcpcdutadydcrfs" Name="X" />
            </Constraint>
            <Constraint Name="EndPoint.Y">
                <Link NodeId="puxrxbxpqxfstwxebxcpcdutadydcrfs" Name="Y" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByLength.pypsub</PyP>
        <Uuid>wrpyyqwbbcsbtfexaedfqpteprdrdaud</Uuid>
        <Name>DivisionPointsByLength</Name>
        <Enabled>True</Enabled>
        <ID>xcwcuwwpvdwatbbaapcwafabqefebfxd</ID>
        <DefaultValues>
            <DefaultValue Name="SegmentLength" Text="Joist spacing">1524.0</DefaultValue>
            <DefaultValue Name="StartLength" Text="Distance before first joist" />
            <DefaultValue Name="EndLength" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="rdvtfrdyfrtqtywcbydeedepxyxccwap" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>xewtuybqatevtapyyxfayxvdacaxpxry</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="rdvtfrdyfrtqtywcbydeedepxyxccwap" Name="StartPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="xcwcuwwpvdwatbbaapcwafabqefebfxd" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveAccess\NodeCalculateLength.pypsub</PyP>
        <Uuid>urfppdvpbqxftvueyaaupptptvtysfbf</Uuid>
        <Name>CalculateLength</Name>
        <Enabled>True</Enabled>
        <ID>qsuyrpcxrspvtftfaqvpbrecywwuecwt</ID>
        <Constraints>
            <Constraint Name="Curve">
                <Link NodeId="rdvtfrdyfrtqtywcbydeedepxyxccwap" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>xsywdsrsaeyatarrxpwpxywdfrbsupub</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value2">0.001</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="qsuyrpcxrspvtftfaqvpbrecywwuecwt" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>afcxpxupvaxvtdfcxpeesdyaucrdwryx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xewtuybqatevtapyyxfayxvdacaxpxry" Name="Distance" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="xsywdsrsaeyatarrxpwpxywdfrbsupub" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveAccess\NodeCalculateLength.pypsub</PyP>
        <Uuid>urfppdvpbqxftvueyaaupptptvtysfbf</Uuid>
        <Name>CalculateLength</Name>
        <Enabled>True</Enabled>
        <ID>vecpquxqavpqtfdeayebrqqtwsqrvpwb</ID>
        <Constraints>
            <Constraint Name="Curve">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>xedctcxpsbbctxdrxavebqwqdxtwuyev</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="afcxpxupvaxvtdfcxpeesdyaucrdwryx" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="vecpquxqavpqtfdeayebrqqtwsqrvpwb" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>tefpetuevppxttxcyyqevuyetetustxd</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="xedctcxpsbbctxdrxavebqwqdxtwuyev" Name="Result" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByLength.pypsub</PyP>
        <Uuid>wrpyyqwbbcsbtfexaedfqpteprdrdaud</Uuid>
        <Name>DivisionPointsByLength</Name>
        <Enabled>True</Enabled>
        <ID>rwvrctabcdxattvxysxbscptbqdfdsxt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentLength">
                <Link NodeId="xcwcuwwpvdwatbbaapcwafabqefebfxd" Name="SegmentLength" />
            </Constraint>
            <Constraint Name="StartLength">
                <Link NodeId="xcwcuwwpvdwatbbaapcwafabqefebfxd" Name="StartLength" />
            </Constraint>
            <Constraint Name="EndLength">
                <Link NodeId="xcwcuwwpvdwatbbaapcwafabqefebfxd" Name="EndLength" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeObjectSwitcher2.pypsub</PyP>
        <Uuid>sfusuxqxpfabtrsuapcpvwqbyuwreqes</Uuid>
        <Name>ObjectSwitcher2</Name>
        <Enabled>True</Enabled>
        <ID>fcauypsfeeautcpfbcydbbvtsytyftrw</ID>
        <DefaultValues>
            <DefaultValue Name="ListSelector" Text="Joist spacing along" />
            <DefaultValue Name="RadioButton1" Text="horizontal" />
            <DefaultValue Name="RadioButton2" Text="Placing line 1" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects1">
                <Link NodeId="tefpetuevppxttxcyyqevuyetetustxd" Name="TrimmedLine.StartPoint" />
            </Constraint>
            <Constraint Name="Objects2">
                <Link NodeId="rwvrctabcdxattvxysxbscptbqdfdsxt" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>qyrcdpdyxsqxtvtqybsapvxvuweecxae</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line.StartPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="rwvrctabcdxattvxysxbscptbqdfdsxt" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>xcvxqwxcwvqstvqtyqqtaqccsdswubaf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value2">0.001</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="vecpquxqavpqtfdeayebrqqtwsqrvpwb" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>catbeqpxsfwpteqaxtvfxwffsetqxubq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="qyrcdpdyxsqxtvtqybsapvxvuweecxae" Name="Distance" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="xcvxqwxcwvqstvqtyqqtaqccsdswubaf" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeObjectSwitcher2.pypsub</PyP>
        <Uuid>sfusuxqxpfabtrsuapcpvwqbyuwreqes</Uuid>
        <Name>ObjectSwitcher2</Name>
        <Enabled>True</Enabled>
        <ID>tuayuapdvqcvtwqayepxrbfbueustuxq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ListSelector">
                <Link NodeId="fcauypsfeeautcpfbcydbbvtsytyftrw" Name="ListSelector" />
            </Constraint>
            <Constraint Name="Objects1">
                <Link NodeId="afcxpxupvaxvtdfcxpeesdyaucrdwryx" Name="Result" />
            </Constraint>
            <Constraint Name="Objects2">
                <Link NodeId="catbeqpxsfwpteqaxtvfxwffsetqxubq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveAccess\NodeCalculateLength.pypsub</PyP>
        <Uuid>urfppdvpbqxftvueyaaupptptvtysfbf</Uuid>
        <Name>CalculateLength</Name>
        <Enabled>True</Enabled>
        <ID>sycyxdxbwdvptpswywuccvtwurtpprpx</ID>
        <Constraints>
            <Constraint Name="Curve">
                <Link NodeId="qpxavarycvxqtqwyxfebsdcwatrcaavw" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>xftbeycseubdtptpbdvesterwaydwpqb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="tuayuapdvqcvtwqayepxrbfbueustuxq" Name="Objects" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="sycyxdxbwdvptpswywuccvtwurtpprpx" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>xypwdddbqwdwtfxebftbvxcucccacfsy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="xftbeycseubdtptpbdvesterwaydwpqb" Name="Result" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="qpxavarycvxqtqwyxfebsdcwatrcaavw" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>qsewxbucdvxptqdrafabadrtddsrsvqp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="fcauypsfeeautcpfbcydbbvtsytyftrw" Name="Objects" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="xypwdddbqwdwtfxebftbvxcucccacfsy" Name="TrimmedLine.StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeVector3DByPoints.pypsub</PyP>
        <Uuid>dbdtwesxrfsqtdbqypsbystdvyvuxufc</Uuid>
        <Name>Vector3DByPoints</Name>
        <Enabled>True</Enabled>
        <ID>bpexydtscstttyppxxdfsxturtrtfwxv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FromPoint">
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line.StartPoint" />
            </Constraint>
            <Constraint Name="ToPoint">
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeGetVectorLengthAngle.pypsub</PyP>
        <Uuid>rrfcrfqyptbctdbyaebduvxstawsvcuy</Uuid>
        <Name>GetVectorLengthAngle</Name>
        <Enabled>True</Enabled>
        <ID>sftrfaypwcrftsupacdsuqsrqwvuttbb</ID>
        <Constraints>
            <Constraint Name="Vector">
                <Link NodeId="bpexydtscstttyppxxdfsxturtrtfwxv" Name="Vector" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>qeasrsbvtbvwtcedxedrwfevpvvqvsst</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="sftrfaypwcrftsupacdsuqsrqwvuttbb" Name="AngleXY" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>scsdvfyaybrstwsuxxfaadfqyfyssues</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ReferencePoint">
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line.StartPoint" />
            </Constraint>
            <Constraint Name="ZAngle">
                <Link NodeId="qeasrsbvtbvwtcedxedrwfevpvvqvsst" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DInXZ.pypsub</PyP>
        <Uuid>wxbccvquttqdtdeearecafaxaqwbyysx</Uuid>
        <Name>Plane3DInXZ</Name>
        <Enabled>True</Enabled>
        <ID>aetupvqarxdwtvuubrexfxtvwtqbbsqy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="PlacementPoint">
                <Link NodeId="scsdvfyaybrstwsuxxfaadfqyfyssues" Name="Objects.StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>uafxraprqtuetyprxaurafqyvybyequd</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Joist depth">609.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>euyfppbrwvxftfqvyydbsswcwdcwryxw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points" ListState="2">
                <Link NodeId="scsdvfyaybrstwsuxxfaadfqyfyssues" Name="Objects.StartPoint" />
                <Link NodeId="scsdvfyaybrstwsuxxfaadfqyfyssues" Name="Objects.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveOffset\NodeOffsetPolyline3DByDistance.pypsub</PyP>
        <Uuid>wufrfetddaeftxwsyvterwwqxuwccvbw</Uuid>
        <Name>OffsetPolyline3DByDistance</Name>
        <Enabled>True</Enabled>
        <ID>ysayxdeaytqutcfayaysycxeyqfsbsep</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Plane">
                <Link NodeId="aetupvqarxdwtvuubrexfxtvwtqbbsqy" Name="Plane" />
            </Constraint>
            <Constraint Name="Distance">
                <Link NodeId="uafxraprqtuetyprxaurafqyvybyequd" Name="Length" />
            </Constraint>
            <Constraint Name="PolylineToOffset">
                <Link NodeId="euyfppbrwvxftfqvyydbsswcwdcwryxw" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>ecvypucwuurftfsbyuufsqdbeduxstbu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ReferencePoint">
                <Link NodeId="scsdvfyaybrstwsuxxfaadfqyfyssues" Name="ReferencePoint" />
            </Constraint>
            <Constraint Name="ZAngle">
                <Link NodeId="sftrfaypwcrftsupacdsuqsrqwvuttbb" Name="AngleXY" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="ysayxdeaytqutcfayaysycxeyqfsbsep" Name="ParallelPolylines" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>spvfxvqptaqqtqvrytatswrbdaqcubyq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="ecvypucwuurftfsbyuufsqdbeduxstbu" Name="Objects.StartPoint" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="ecvypucwuurftfsbyuufsqdbeduxstbu" Name="Objects.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>xawrvbteawqxtucybpabcwcpdcbtxdwp</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="appvpraxsvvbtpxtaarxdvdbxqbpqepa" Name="Length" />
            </Constraint>
            <Constraint Name="EndDistance">
                <Link NodeId="appvpraxsvvbtpxtaarxdvdbxqbpqepa" Name="Length" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="spvfxvqptaqqtqvrytatswrbdaqcubyq" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>cpyvvaewxeuutbysyyxqdsrsfffsuetf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="XYReferencePoint" Visible="false" />
            <DefaultValue Name="XYReferencePoint.X" Visible="false" />
            <DefaultValue Name="XYReferencePoint.Y" Visible="false" />
            <DefaultValue Name="XYReferencePoint.Z" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="wcdfdsvqfpyatcwfxsuyrbsxxedxqvax" Name="Rectangle" />
            </Constraint>
            <Constraint Name="Path" ListState="2">
                <Link NodeId="xawrvbteawqxtucybpabcwcpdcbtxdwp" Name="TrimmedLine" />
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>rfevutbqbuqetwffbaxwqsxbvquubdpf</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify" ListState="2">
                <Link NodeId="cpyvvaewxeuutbysyyxqdsrsfffsuetf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeRectangle3D.pypsub</PyP>
        <Uuid>yererxebararttwyxtfpvbdvqyyayypa</Uuid>
        <Name>Rectangle3D</Name>
        <Enabled>True</Enabled>
        <ID>vdwpsdcfrcfatexvxqyywxyuxtrcycqu</ID>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint" Visible="false" />
            <DefaultValue Name="PlacementPoint.X" Visible="false" />
            <DefaultValue Name="PlacementPoint.Y" Visible="false" />
            <DefaultValue Name="PlacementPoint.Z" Visible="false" />
            <DefaultValue Name="Length">25.4</DefaultValue>
            <DefaultValue Name="Width">25.4</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition" Visible="false">1327</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition" Visible="false">1327</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>addstsyvdcvbtvseydttaxtvextewuby</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Web holdback">609.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>perfubrrfbeftrseyspbprtdtqbyarvw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="addstsyvdcvbtvseydttaxtvextewuby" Name="Length" />
            </Constraint>
            <Constraint Name="EndDistance">
                <Link NodeId="addstsyvdcvbtvseydttaxtvextewuby" Name="Length" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveAccess\NodeCalculateLength.pypsub</PyP>
        <Uuid>urfppdvpbqxftvueyaaupptptvtysfbf</Uuid>
        <Name>CalculateLength</Name>
        <Enabled>True</Enabled>
        <ID>rvtpyvpaquwqtfxsaeyretsbdqveyaad</ID>
        <Constraints>
            <Constraint Name="Curve">
                <Link NodeId="perfubrrfbeftrseyspbprtdtqbyarvw" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>wycdquuyyyrutuvqyfvxpebarpewbqpr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Max top spacing">1219.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>pebeseurxcyctsusbspxfryqaqvxfcbq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Round">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="rvtpyvpaquwqtfxsaeyretsbdqveyaad" Name="Length" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="wycdquuyyyrutuvqyfvxpebarpewbqpr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByCount.pypsub</PyP>
        <Uuid>tteqwcvutbcvtsrpxscyuyawceeubxur</Uuid>
        <Name>DivisionPointsByCount</Name>
        <Enabled>True</Enabled>
        <ID>dutxbftfeuxetydtbversxweuxpssdsw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentCount">
                <Link NodeId="pebeseurxcyctsusbspxfryqaqvxfcbq" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="perfubrrfbeftrseyspbprtdtqbyarvw" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>rxyyevtbqbtytxxvytaqxvydadestuyt</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="dutxbftfeuxetydtbversxweuxpssdsw" Name="SegmentCount" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>qaytfceyqscetbuyxrtebvfasusyquyf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="addstsyvdcvbtvseydttaxtvextewuby" Name="Length" />
            </Constraint>
            <Constraint Name="EndDistance">
                <Link NodeId="addstsyvdcvbtvseydttaxtvextewuby" Name="Length" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="xawrvbteawqxtucybpabcwcpdcbtxdwp" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByCount.pypsub</PyP>
        <Uuid>tteqwcvutbcvtsrpxscyuyawceeubxur</Uuid>
        <Name>DivisionPointsByCount</Name>
        <Enabled>True</Enabled>
        <ID>ettswxexfwyatfqqbdxaqwxbpqpraebu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentCount">
                <Link NodeId="rxyyevtbqbtytxxvytaqxvydadestuyt" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="qaytfceyqscetbuyxrtebvfasusyquyf" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>drcwsfyabtuxtxwcasebetsvpdtdttqw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(top_points, bottom_points):    
    web_points_list = []
    
    # for top_points, bottom_points in zip(web_points_list, bottom_points_list):
        
    web_points = []
        # web_points.append(top_points[0])
        
    points = 1
    
    web_points.append(top_points[0])
    
    for bottom_point in bottom_points:
        web_points.append(bottom_point)
        web_points.append(top_points[points])
        points += 1
    
    return web_points</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="dutxbftfeuxetydtbversxweuxpssdsw" Name="Points" />
                <Link NodeId="ettswxexfwyatfqqbdxaqwxbpqpraebu" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>vrqvtbyupyattresytrdsappdcsqffrt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points" ListState="3">
                <Link NodeId="drcwsfyabtuxtxwcasebetsvpdtdttqw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>xpbwprxedvqytvyeauyfqapueyavfebc</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="vdwpsdcfrcfatexvxqyywxyuxtrcycqu" Name="Rectangle" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="vrqvtbyupyattresytrdsappdcsqffrt" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>xqfauyxpbcyctarbbpuxxucrbxrdfftp</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify" ListState="2">
                <Link NodeId="rfevutbqbuqetwffbaxwqsxbvquubdpf" Name="Object" />
                <Link NodeId="xpbwprxedvqytvyeauyfqapueyavfebc" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeObjectSwitcher2.pypsub</PyP>
        <Uuid>sfusuxqxpfabtrsuapcpvwqbyuwreqes</Uuid>
        <Name>ObjectSwitcher2</Name>
        <Enabled>True</Enabled>
        <ID>sbrsdtubfyufttupacaqfdddwadfwqqd</ID>
        <DefaultValues>
            <DefaultValue Name="ListSelector" Text="Joist rotation">2</DefaultValue>
            <DefaultValue Name="RadioButton1" Text="Placement line 1" />
            <DefaultValue Name="RadioButton2" Text="User defined" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects1">
                <Link NodeId="rfevutbqbuqetwffbaxwqsxbvquubdpf" Name="Object" />
            </Constraint>
            <Constraint Name="Objects2">
                <Link NodeId="xqfauyxpbcyctarbbpuxxucrbxrdfftp" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>cdxayaetswcrtbryyrxtptsccctvdrwr</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="sbrsdtubfyufttupacaqfdddwadfwqqd" Name="ListSelector" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeDoubleInput.pypsub</PyP>
        <Uuid>50abcd26-a099-4589-b320-87a44d46e4de</Uuid>
        <Name>Double Input</Name>
        <Enabled>True</Enabled>
        <ID>fcwcacrsqdxbtbyaxwfvepcqawbtrevy</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Rotation angle" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsEnabled">
                <Link NodeId="cdxayaetswcrtbryyrxtptsccctvdrwr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeVector3DByPoints.pypsub</PyP>
        <Uuid>dbdtwesxrfsqtdbqypsbystdvyvuxufc</Uuid>
        <Name>Vector3DByPoints</Name>
        <Enabled>True</Enabled>
        <ID>yyspqcqrvbdwtyqcxtwpdfyyprcbdaxa</ID>
        <Constraints>
            <Constraint Name="FromPoint">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line.StartPoint" />
            </Constraint>
            <Constraint Name="ToPoint">
                <Link NodeId="affftetstedwtaaqywftfcdewcwxcuvs" Name="Line.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeGetVectorLengthAngle.pypsub</PyP>
        <Uuid>rrfcrfqyptbctdbyaebduvxstawsvcuy</Uuid>
        <Name>GetVectorLengthAngle</Name>
        <Enabled>True</Enabled>
        <ID>tfbypyatvvdbtxayaaaxueaccraepbuc</ID>
        <Constraints>
            <Constraint Name="Vector">
                <Link NodeId="yyspqcqrvbdwtyqcxtwpdfyyprcbdaxa" Name="Vector" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>pweexdaesffetetpxbvxxaqexdceddxs</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tfbypyatvvdbtxayaaaxueaccraepbuc" Name="AngleXY" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeVectorRotate.pypsub</PyP>
        <Uuid>yuqfsxpffvsetppwbfxayqytreeyruuf</Uuid>
        <Name>VectorRotate</Name>
        <Enabled>True</Enabled>
        <ID>qpqweutrcfuctbypxvbcsvabpedstwxf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ZAngle">
                <Link NodeId="pweexdaesffetetpxbvxxaqexdceddxs" Name="Result" />
            </Constraint>
            <Constraint Name="VectorToRotate">
                <Link NodeId="yyspqcqrvbdwtyqcxtwpdfyyprcbdaxa" Name="Vector" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeGetVectorLengthAngle.pypsub</PyP>
        <Uuid>rrfcrfqyptbctdbyaebduvxstawsvcuy</Uuid>
        <Name>GetVectorLengthAngle</Name>
        <Enabled>True</Enabled>
        <ID>qtxpwfsecdqttcbuarefsspbcbbtdqdc</ID>
        <Constraints>
            <Constraint Name="Vector">
                <Link NodeId="qpqweutrcfuctbypxvbcsvabpedstwxf" Name="Vector" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeObjectSwitcher2.pypsub</PyP>
        <Uuid>sfusuxqxpfabtrsuapcpvwqbyuwreqes</Uuid>
        <Name>ObjectSwitcher2</Name>
        <Enabled>True</Enabled>
        <ID>xdttcerutatutvxsabdtquyxxywwxcdt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ListSelector">
                <Link NodeId="sbrsdtubfyufttupacaqfdddwadfwqqd" Name="ListSelector" />
            </Constraint>
            <Constraint Name="Objects1">
                <Link NodeId="qtxpwfsecdqttcbuarefsspbcbbtdqdc" Name="AngleXZ" />
            </Constraint>
            <Constraint Name="Objects2">
                <Link NodeId="fcwcacrsqdxbtbyaxwfvepcqawbtrevy" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotateByAxis.pypsub</PyP>
        <Uuid>6acacaa8-48f2-4e01-8752-fc50bf7c02c7</Uuid>
        <Name>RotateByAxis</Name>
        <Enabled>True</Enabled>
        <ID>vaarssvfaytetctwxrqrsqrbvurrrbdf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Angle">
                <Link NodeId="xdttcerutatutvxsabdtquyxxywwxcdt" Name="Objects" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="xqfauyxpbcyctarbbpuxxucrbxrdfftp" Name="Object" />
            </Constraint>
            <Constraint Name="RotationAxis">
                <Link NodeId="qsewxbucdvxptqdrafabadrtddsrsvqp" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>qxefvpxfbeaytwdbaeybwacseyefcbfr</ID>
        <DefaultValues>
            <DefaultValue Name="Layer">0</DefaultValue>
            <DefaultValue Name="Pen">1</DefaultValue>
            <DefaultValue Name="Stroke">1</DefaultValue>
            <DefaultValue Name="Color">17</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="vaarssvfaytetctwxrqrsqrbvurrrbdf" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>