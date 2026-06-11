<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="8" Text="Main input">
            <Expander TextId="5" Text="Placmeent">
                <Node ID="rbvapsrbsqbwtdqextebusapervterev" />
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
        <Tab Text="Format props">
            <Expander Text="Format properties">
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
        <SubElements>Joist.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurvesInput\NodeLine3DInput.pypsub</PyP>
        <Uuid>xdfceeaebfpbtatqbsdycrxpdbqrybsu</Uuid>
        <Name>Line3DInput</Name>
        <Enabled>True</Enabled>
        <ID>rbvapsrbsqbwtdqextebusapervterev</ID>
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
            <DefaultValue Name="PlacementPointYPosition" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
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
        <ID>appvpraxsvvbtpxtaarxdvdbxqbpqepa</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Bottom cord holdback">914.4</DefaultValue>
        </DefaultValues>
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
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Vector\NodeVector3DByPoints.pypsub</PyP>
        <Uuid>dbdtwesxrfsqtdbqypsbystdvyvuxufc</Uuid>
        <Name>Vector3DByPoints</Name>
        <Enabled>True</Enabled>
        <ID>bpexydtscstttyppxxdfsxturtrtfwxv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FromPoint">
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line.StartPoint" />
            </Constraint>
            <Constraint Name="ToPoint">
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line.EndPoint" />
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
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line.StartPoint" />
            </Constraint>
            <Constraint Name="ZAngle">
                <Link NodeId="qeasrsbvtbvwtcedxedrwfevpvvqvsst" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line" />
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
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>euyfppbrwvxftfqvyydbsswcwdcwryxw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">2</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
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
            <Constraint Name="Path">
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line" />
                <Link NodeId="xawrvbteawqxtucybpabcwcpdcbtxdwp" Name="TrimmedLine" />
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
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line" />
            </Constraint>
        </Constraints>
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
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>perfubrrfbeftrseyspbprtdtqbyarvw</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="addstsyvdcvbtvseydttaxtvextewuby" Name="Length" />
            </Constraint>
            <Constraint Name="EndDistance">
                <Link NodeId="addstsyvdcvbtvseydttaxtvextewuby" Name="Length" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="rbvapsrbsqbwtdqextebusapervterev" Name="Line" />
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
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMergeMixed.pypsub</PyP>
        <Uuid>qtqcsfpcrsdatfcxxrqyduybfwtyqtwt</Uuid>
        <Name>ListMergeMixed</Name>
        <Enabled>True</Enabled>
        <ID>xcxyebwdbtyctrscyttpwrvbsvbswpdv</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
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
            <DefaultValue Name="PointCount">13</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="xcxyebwdbtyctrscyttpwrvbsvbswpdv" Name="MergedList" />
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
                <Link NodeId="cpyvvaewxeuutbysyyxqdsrsfffsuetf" Name="Object" />
                <Link NodeId="xpbwprxedvqytvyeauyfqapueyavfebc" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>