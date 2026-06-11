<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="9" Text="Tab name">
            <Expander TextId="23" Text="Layout">
                <Node ID="ydccttrbwqyqtcutapafwxbbfewyypsq" />
            </Expander>
            <Expander TextId="26" Text="Joint locations">
                <Node ID="dbduwwesbuptteswxctfapepyrsrvxba" />
            </Expander>
            <Expander TextId="27" Text="Opening">
                <Node ID="ausqetdyrquvtuqsyfwuaspubpptuvpf" />
                <Node ID="bdyaupdbyydttbvsacefxprfetrsrwtp" />
                <Node ID="syayyxtwwufptscbbsdcypcyqtqtfwvq" />
            </Expander>
            <Expander TextId="28" Text="Member thicknesses">
                <Node ID="dvsffvycudsrtdpvxyaqbdpqwuwqyfbu" />
                <Node ID="qebxwtqaxxsstycsxqesrudxssvdayaf" />
                <Node ID="rfeqypqfbdwatpesxvwyrtaqdqutvdxa" />
            </Expander>
            <Expander TextId="29" Text="Joint">
                <Node ID="petcyqxepfqvtcaybdyrfbwxxtdrbsps" />
                <Node ID="csbctpcvespetrpabuysrtqtvfycxtuf" />
                <Node ID="ftdudepycwxctafyxtptcctstspsfcxr" />
                <Node ID="qveutxvqyfqstwxyavtcqtpwceawacsc" />
                <Node ID="earvbxccexqytdbbbddstrbfbcyeaxcx" />
                <Node ID="cyxstufyvswbtycxyvdybpueeefcdqsa" />
                <Node ID="brdvyvqyvvvettxxacyvcpvwpcaxsfcv" />
                <Node ID="xuprdesyxwppteaqxweypdsyxqyecbtu" />
            </Expander>
            <Expander TextId="38" Text="Segment lengths">
                <Node ID="puaepvxqpxfrtqwdyawyfxcdbpybaeaw" />
                <Node ID="txwqdpypdbsctdrfbpfyscbsyxrqfxta" />
                <Node ID="baxuaypaxvpftrryxspepcraeuctcueq" />
                <Node ID="cpdeqvwyuafuteyyyuwtrqadtpxdxspv" />
                <Node ID="wuxaqyvpxyqstyrabxpwffscaatdpdba" />
                <Node ID="rptudwatewcqtpdeaxusrspucuqxqcyw" />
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
        <SubElements>Culvert layout.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurvesInput\NodePolyline3DInput.pypsub</PyP>
        <Uuid>asquwfqrcxurtxpvbwxpcrxbcppewbee</Uuid>
        <Name>Polyline3DInput</Name>
        <Enabled>True</Enabled>
        <ID>ydccttrbwqyqtcutapafwxbbfewyypsq</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Culvert layout, draw a 3 edge polyline with the first and last edge showing the end skews and the middle line showing the culvert length" />
            <DefaultValue Name="Polyline" Text="Culvert layout" />
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>sqcdbxdqptbttdwsbfwrwtptavtpbuda</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="ydccttrbwqyqtcutapafwxbbfewyypsq" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeRadioButtonGroup.pypsub</PyP>
        <Uuid>8DBFE38F-EFD8-48C4-9510-F5EC76E0F345</Uuid>
        <Name>RadioButtonGroup</Name>
        <Enabled>True</Enabled>
        <ID>petcyqxepfqvtcaybdyrfbwxxtdrbsps</ID>
        <DefaultValues>
            <DefaultValue Name="RadioButtonGroup">1</DefaultValue>
            <DefaultValue Name="Value0" Text="Off" />
            <DefaultValue Name="Value1" Text="Automatic" />
            <DefaultValue Name="Value2" Text="Manual" />
            <DefaultValue Name="Value3" Text="_" />
            <DefaultValue Name="Value4" Text="_" />
            <DefaultValue Name="Value5" Text="_" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorEqualIndex.pypsub</PyP>
        <Uuid>edbf5a8d-3ffc-44a0-9fae-ed282f78eaba</Uuid>
        <Name>OperatorEqualIndex</Name>
        <Enabled>True</Enabled>
        <ID>vvwssfettcaatabcbqxtdytptxxwbdat</ID>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="petcyqxepfqvtcaybdyrfbwxxtdrbsps" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurvesInput\NodePolyline3DInput.pypsub</PyP>
        <Uuid>asquwfqrcxurtxpvbwxpcrxbcppewbee</Uuid>
        <Name>Polyline3DInput</Name>
        <Enabled>True</Enabled>
        <ID>dbduwwesbuptteswxctfapepyrsrvxba</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Joint locations" />
            <DefaultValue Name="Polyline" Text="Joint locations" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="PointSelectElements">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge" />
            </Constraint>
            <Constraint Name="EnableInput">
                <Link NodeId="vvwssfettcaatabcbqxtdytptxxwbdat" Name="IsValue2" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;clear span</Name>
        <Enabled>True</Enabled>
        <ID>ausqetdyrquvtuqsyfwuaspubpptuvpf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Clear span">2438.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;clear height</Name>
        <Enabled>True</Enabled>
        <ID>bdyaupdbyydttbvsacefxprfetrsrwtp</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Clear height">1828.8</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;haunch</Name>
        <Enabled>True</Enabled>
        <ID>syayyxtwwufptscbbsdcypcyqtqtfwvq</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Haunch">203.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;top slab</Name>
        <Enabled>True</Enabled>
        <ID>dvsffvycudsrtdpvxyaqbdpqwuwqyfbu</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Top slab">254.0</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;bottom slab</Name>
        <Enabled>True</Enabled>
        <ID>qebxwtqaxxsstycsxqesrudxssvdayaf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Bottom slab">304.8</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;walls</Name>
        <Enabled>True</Enabled>
        <ID>rfeqypqfbdwatpesxvwyrtaqdqutvdxa</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Walls">254.0</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorOr.pypsub</PyP>
        <Uuid>0ADBF939-9830-4D32-9208-299898FE9ECA</Uuid>
        <Name>OperatorOr</Name>
        <Enabled>True</Enabled>
        <ID>uaysyrfbecpqtpttawpburbqcatctvru</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="vvwssfettcaatabcbqxtdytptxxwbdat" Name="IsValue1" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="vvwssfettcaatabcbqxtdytptxxwbdat" Name="IsValue2" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;slope</Name>
        <Enabled>True</Enabled>
        <ID>cyxstufyvswbtycxyvdybpueeefcdqsa</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Slope">38.1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="uaysyrfbecpqtpttawpburbqcatctvru" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;bell width</Name>
        <Enabled>True</Enabled>
        <ID>earvbxccexqytdbbbddstrbfbcyeaxcx</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Bell width">88.9</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="cyxstufyvswbtycxyvdybpueeefcdqsa" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;spigot width</Name>
        <Enabled>True</Enabled>
        <ID>qveutxvqyfqstwxyavtcqtpwceawacsc</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Spigot width">76.2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="earvbxccexqytdbbbddstrbfbcyeaxcx" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;groove depth</Name>
        <Enabled>True</Enabled>
        <ID>ftdudepycwxctafyxtptcctstspsfcxr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Groove depth">101.6</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="qveutxvqyfqstwxyavtcqtpwceawacsc" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;joint width</Name>
        <Enabled>True</Enabled>
        <ID>csbctpcvespetrpabuysrtqtvfycxtuf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Joint width">12.7</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="ftdudepycwxctafyxtptcctstspsfcxr" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;flip joint</Name>
        <Enabled>True</Enabled>
        <ID>brdvyvqyvvvettxxacyvcpvwpcaxsfcv</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Flip joint" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;flip last joint</Name>
        <Enabled>True</Enabled>
        <ID>xuprdesyxwppteaqxweypdsyxqyecbtu</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Flip last joint">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;min length</Name>
        <Enabled>True</Enabled>
        <ID>txwqdpypdbsctdrfbpfyscbsyxrqfxta</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Minimum length">457.2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="vvwssfettcaatabcbqxtdytptxxwbdat" Name="IsValue1" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;max length</Name>
        <Enabled>True</Enabled>
        <ID>puaepvxqpxfrtqwdyawyfxcdbpybaeaw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Maximum length">1524.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="txwqdpypdbsctdrfbpfyscbsyxrqfxta" Name="IsVisible" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>tuawdxccawxatbaqbaruuabtartsbvtu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="ydccttrbwqyqtcutapafwxbbfewyypsq" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>erpfawvsvcaettyayvubqcpbyubuxdxw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="rfeqypqfbdwatpesxvwyrtaqdqutvdxa" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>fcfcqvwrwupwtwaqxfbttadrffxeccud</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="ausqetdyrquvtuqsyfwuaspubpptuvpf" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="erpfawvsvcaettyayvubqcpbyubuxdxw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeMassAddition.pypsub</PyP>
        <Uuid>vesppcyscbdytqbayqsywybspwtadwye</Uuid>
        <Name>MassAddition</Name>
        <Enabled>True</Enabled>
        <ID>rqsrqdqvwbfqtqfqavcuxbfwusdppdbc</ID>
        <Constraints>
            <Constraint Name="AdditionValues">
                <Link NodeId="bdyaupdbyydttbvsacefxprfetrsrwtp" Name="Length" />
                <Link NodeId="qebxwtqaxxsstycsxqesrudxssvdayaf" Name="Length" />
                <Link NodeId="dvsffvycudsrtdpvxyaqbdpqwuwqyfbu" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>avaaxqcaqvuftuvqxtcubfqwpafcppdd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="StartDistance">-30480.0</DefaultValue>
            <DefaultValue Name="EndDistance">-30480.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Line">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeRectangleObject.pypsub</PyP>
        <Uuid>xscawswrwqyxtyusatccccvvtuqtruwe</Uuid>
        <Name>RectangleObject</Name>
        <Enabled>True</Enabled>
        <ID>dfxqexwtyfvxtffvayfpewdvvftwxpff</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="fcfcqvwrwupwtwaqxfbttadrffxeccud" Name="Result" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="rqsrqdqvwbfqtqfqavcuxbfwusdppdbc" Name="Result" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="avaaxqcaqvuftuvqxtcubfqwpafcppdd" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>xfwfdrrbeeuptbddapxyrrfcdxwqfpdv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge.StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DByPoints.pypsub</PyP>
        <Uuid>aycpvpyfcrqctypexsudqrwdqbxxvteb</Uuid>
        <Name>Plane3DByPoints</Name>
        <Enabled>True</Enabled>
        <ID>ffsaqaxebxbptsbvxsvrsyptfuyxeufw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Point1">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge.StartPoint" />
            </Constraint>
            <Constraint Name="Point2">
                <Link NodeId="ydccttrbwqyqtcutapafwxbbfewyypsq" Name="Polyline.StartPoint" />
            </Constraint>
            <Constraint Name="Point3">
                <Link NodeId="xfwfdrrbeeuptbddapxyrrfcdxwqfpdv" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeCutPolyhedronWithPlane.pypsub</PyP>
        <Uuid>a63dbd1b-25f5-4712-8050-e68181780ed1</Uuid>
        <Name>CutPolyhedronWithPlane</Name>
        <Enabled>True</Enabled>
        <ID>rwberybrstbptuduabaqtdacvucpvsba</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Polyhedron">
                <Link NodeId="dfxqexwtyfvxtffvayfpewdvvftwxpff" Name="Object" />
            </Constraint>
            <Constraint Name="Plane">
                <Link NodeId="ffsaqaxebxbptsbvxsvrsyptfuyxeufw" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>urwsqccddfbatweexutpqytpwxwrbeav</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="tuawdxccawxatbaqbaruuabtartsbvtu" Name="Edge.StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DByPoints.pypsub</PyP>
        <Uuid>aycpvpyfcrqctypexsudqrwdqbxxvteb</Uuid>
        <Name>Plane3DByPoints</Name>
        <Enabled>True</Enabled>
        <ID>yrywwyutpbpvtepabwaxepuwuwqbrcsx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Point1">
                <Link NodeId="tuawdxccawxatbaqbaruuabtartsbvtu" Name="Edge.StartPoint" />
            </Constraint>
            <Constraint Name="Point2">
                <Link NodeId="ydccttrbwqyqtcutapafwxbbfewyypsq" Name="Polyline.EndPoint" />
            </Constraint>
            <Constraint Name="Point3">
                <Link NodeId="urwsqccddfbatweexutpqytpwxwrbeav" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeCutPolyhedronWithPlane.pypsub</PyP>
        <Uuid>a63dbd1b-25f5-4712-8050-e68181780ed1</Uuid>
        <Name>CutPolyhedronWithPlane</Name>
        <Enabled>True</Enabled>
        <ID>sfucrquqcbpctdsvbtvwwweqbxduduxs</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Polyhedron">
                <Link NodeId="rwberybrstbptuduabaqtdacvucpvsba" Name="PolyhedronAbove" />
            </Constraint>
            <Constraint Name="Plane">
                <Link NodeId="yrywwyutpbpvtepabwaxepuwuwqbrcsx" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeRectangle3D.pypsub</PyP>
        <Uuid>yererxebararttwyxtfpvbdvqyyayypa</Uuid>
        <Name>Rectangle3D</Name>
        <Enabled>True</Enabled>
        <ID>qryxerdyeuyrtcueyuaswrxatfdfwwfe</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(254.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="ausqetdyrquvtuqsyfwuaspubpptuvpf" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="bdyaupdbyydttbvsacefxprfetrsrwtp" Name="Length" />
            </Constraint>
            <Constraint Name="PlacementPoint.X">
                <Link NodeId="rfeqypqfbdwatpesxvwyrtaqdqutvdxa" Name="Length" />
            </Constraint>
            <Constraint Name="PlacementPoint.Y">
                <Link NodeId="qebxwtqaxxsstycsxqesrudxssvdayaf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>qtextetwpvrptqptyeycctdfvtycvbft</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="qryxerdyeuyrtcueyuaswrxatfdfwwfe" Name="Rectangle" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="avaaxqcaqvuftuvqxtcubfqwpafcppdd" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>ydaxqcdwvxyvttrdbcpwaauwqusuyywd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x / cos(45/180*3.14159265)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="syayyxtwwufptscbbsdcypcyqtqtfwvq" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListIntegerInput.pypsub</PyP>
        <Uuid>dxytycqtdddwtwepyyfxybecbawtruyd</Uuid>
        <Name>ListIntegerInput</Name>
        <Enabled>True</Enabled>
        <ID>apayaxabqryrteedaqdsvwuxbsddyqfu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Numbers">[0;2;5;8]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>qsxqaqxbbcfptqxyyqfdatbxubwyqqae</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="apayaxabqryrteedaqdsvwuxbsddyqfu" Name="Numbers" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="qtextetwpvrptqptyeycctdfvtycvbft" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeRectangleObject.pypsub</PyP>
        <Uuid>xscawswrwqyxtyusatccccvvtuqtruwe</Uuid>
        <Name>RectangleObject</Name>
        <Enabled>True</Enabled>
        <ID>vyqtwuyddyectruqaresqdcbrfruybab</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="RotationAngle">45.0</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1290</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1290</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="ydaxqcdwvxyvttrdbcpwaauwqusuyywd" Name="Result" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="ydaxqcdwvxyvttrdbcpwaauwqusuyywd" Name="Result" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="qsxqaqxbbcfptqxyyqfdatbxubwyqqae" Name="Edge" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>updxxdfdrepttvqbxaeqxbsbcxxqexyu</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="qtextetwpvrptqptyeycctdfvtycvbft" Name="Object" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="vyqtwuyddyectruqaresqdcbrfruybab" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>tatrabbwsaqetcepbuyauuyatbcpdbqb</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="sfucrquqcbpctdsvbtvwwweqbxduduxs" Name="PolyhedronBelow" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="updxxdfdrepttvqbxaeqxbsbcxxqexyu" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListIntegerInput.pypsub</PyP>
        <Uuid>dxytycqtdddwtwepyyfxybecbawtruyd</Uuid>
        <Name>ListIntegerInput</Name>
        <Enabled>True</Enabled>
        <ID>pscerfpyctbetfwexaybqsttfpfapsra</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Numbers">[7;5;3;0]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>ppcwvwexuurttsdaauvvqwrttpfxddrt</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vvwssfettcaatabcbqxtdytptxxwbdat" Name="IsValue2" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="dbduwwesbuptteswxctfapepyrsrvxba" Name="Polyline.Points" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge.StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeBSpline3D.pypsub</PyP>
        <Uuid>exwtqvcdurudtbuaxcpuxfdedydraqwu</Uuid>
        <Name>BSpline3D</Name>
        <Enabled>True</Enabled>
        <ID>qexbcatdrwcftruqxxaxuxpdpepqseqa</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">2</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge.StartPoint" />
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>uftesqvadewytceqyrdywpxwqdxxqeyv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="ppcwvwexuurttsdaauvvqwrttpfxddrt" Name="OutputObject" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="qexbcatdrwcftruqxxaxuxpdpepqseqa" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>xqsaefrywqqtttcpxdcwbsqcbxstwssr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">8</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="sfucrquqcbpctdsvbtvwwweqbxduduxs" Name="PolyhedronBelow" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>fvccbcsauswstsyeaturfdpycvstrbqq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">9</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="sfucrquqcbpctdsvbtvwwweqbxduduxs" Name="PolyhedronBelow" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>vsswtvsrvurxtwypawtrqsscfvcwsvfe</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="sfucrquqcbpctdsvbtvwwweqbxduduxs" Name="PolyhedronBelow" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeObjectCenterPoint.pypsub</PyP>
        <Uuid>etbapwvreysvtrqpysucqptsvbruetda</Uuid>
        <Name>ObjectCenterPoint</Name>
        <Enabled>True</Enabled>
        <ID>wusftwddpadftfsbyuewxpwsxtppvcps</ID>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="vsswtvsrvurxtwypawtrqsscfvcwsvfe" Name="Edge" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetEdge.pypsub</PyP>
        <Uuid>vuwsdpxxctcatqrtbfrswyrqwbvfwdar</Uuid>
        <Name>GetEdge</Name>
        <Enabled>True</Enabled>
        <ID>bqbqcrbrcdavtexbybcqasscdcuyvuxu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Index">7</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="sfucrquqcbpctdsvbtvwwweqbxduduxs" Name="PolyhedronBelow" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeObjectCenterPoint.pypsub</PyP>
        <Uuid>etbapwvreysvtrqpysucqptsvbruetda</Uuid>
        <Name>ObjectCenterPoint</Name>
        <Enabled>True</Enabled>
        <ID>barwecfqxtwutespxpfctxfuyvusevbx</ID>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="bqbqcrbrcdavtexbybcqasscdcuyvuxu" Name="Edge" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeBSpline3D.pypsub</PyP>
        <Uuid>exwtqvcdurudtbuaxcpuxfdedydraqwu</Uuid>
        <Name>BSpline3D</Name>
        <Enabled>True</Enabled>
        <ID>qffuxtaarabftewyxrpsvpxfwryydqsv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">2</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="wusftwddpadftfsbyuewxpwsxtppvcps" Name="CenterPoint" />
                <Link NodeId="barwecfqxtwutespxpfctxfuyvusevbx" Name="CenterPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>udddupxcexvqttbcxersbqfffvdpwpsw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.StartPoint" />
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.EndPoint" />
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.StartPoint" />
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.EndPoint" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="qffuxtaarabftewyxrpsvpxfwryydqsv" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>eqpvwtpdpfxvteedyabfueqvpbytefyv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="udddupxcexvqttbcxersbqfffvdpwpsw" Name="ClosestPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="barwecfqxtwutespxpfctxfuyvusevbx" Name="CenterPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Constants\NodeConstant0.pypsub</PyP>
        <Uuid>AA392D9A-7321-478E-8BBB-F9224D42B77C</Uuid>
        <Name>Constant0</Name>
        <Enabled>True</Enabled>
        <ID>rppxfdpudcuytbycxqfpyfwvvyaqadvs</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorEqual.pypsub</PyP>
        <Uuid>A2F6023A-6ABC-4D7E-A366-5BAA3028919D</Uuid>
        <Name>OperatorEqual</Name>
        <Enabled>True</Enabled>
        <ID>rbfurreusysbteaaarybqfeptuxssqxv</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="eqpvwtpdpfxvteedyabfueqvpbytefyv" Name="Distance" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="rppxfdpudcuytbycxqfpyfwvvyaqadvs" Name="Value0" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeMassAddition.pypsub</PyP>
        <Uuid>vesppcyscbdytqbayqsywybspwtadwye</Uuid>
        <Name>MassAddition</Name>
        <Enabled>True</Enabled>
        <ID>aafbfvwtevxftxywxftfvqebvveaxfws</ID>
        <Constraints>
            <Constraint Name="AdditionValues">
                <Link NodeId="rbfurreusysbteaaarybqfeptuxssqxv" Name="EqualResult" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>dvxqctsyqfewtrsebdwqwfuafbwaderw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="aafbfvwtevxftxywxftfvqebvveaxfws" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>svvtprrqaqqvtuqqbdtuuccrwbesewre</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="rbfurreusysbteaaarybqfeptuxssqxv" Name="UnequalResult" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="eqpvwtpdpfxvteedyabfueqvpbytefyv" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMinimum.pypsub</PyP>
        <Uuid>fevbrruacxcatxxtxpaeyyctwxwsdpsu</Uuid>
        <Name>Minimum</Name>
        <Enabled>True</Enabled>
        <ID>cfsyytducrautetcxayfpupcbfcudywf</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="svvtprrqaqqvtuqqbdtuuccrwbesewre" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>uutusvabqdfctquxbssurqxvpxsdrupw</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="dvxqctsyqfewtrsebdwqwfuafbwaderw" Name="Result" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="rppxfdpudcuytbycxqfpyfwvvyaqadvs" Name="Value0" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="cfsyytducrautetcxayfpupcbfcudywf" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>twfaxsxeqffvtbsxywusvysufxypcpss</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="udddupxcexvqttbcxersbqfffvdpwpsw" Name="ClosestPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="wusftwddpadftfsbyuewxpwsxtppvcps" Name="CenterPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorEqual.pypsub</PyP>
        <Uuid>A2F6023A-6ABC-4D7E-A366-5BAA3028919D</Uuid>
        <Name>OperatorEqual</Name>
        <Enabled>True</Enabled>
        <ID>vyrefsdcqsdttcpcbqarqbxfypedpyvs</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="twfaxsxeqffvtbsxywusvysufxypcpss" Name="Distance" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="rppxfdpudcuytbycxqfpyfwvvyaqadvs" Name="Value0" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeMassAddition.pypsub</PyP>
        <Uuid>vesppcyscbdytqbayqsywybspwtadwye</Uuid>
        <Name>MassAddition</Name>
        <Enabled>True</Enabled>
        <ID>tbfpuxtfeeartqvrydfttaradxubfpdy</ID>
        <Constraints>
            <Constraint Name="AdditionValues">
                <Link NodeId="vyrefsdcqsdttcpcbqarqbxfypedpyvs" Name="EqualResult" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>vvrweeqrutvxtcwxyrcuxxqetwyptvwd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tbfpuxtfeeartqvrydfttaradxubfpdy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>uxtbppbrrptptcfdystfssfstptdstcb</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vyrefsdcqsdttcpcbqarqbxfypedpyvs" Name="UnequalResult" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="twfaxsxeqffvtbsxywusvysufxypcpss" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMinimum.pypsub</PyP>
        <Uuid>fevbrruacxcatxxtxpaeyyctwxwsdpsu</Uuid>
        <Name>Minimum</Name>
        <Enabled>True</Enabled>
        <ID>efvwrfvqbwfytuexayufvwbwuarscarw</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="uxtbppbrrptptcfdystfssfstptdstcb" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>rqxesuxrecbptpqqbbeprqwsbsrxysey</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vvrweeqrutvxtcwxyrcuxxqetwyptvwd" Name="Result" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="rppxfdpudcuytbycxqfpyfwvvyaqadvs" Name="Value0" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="efvwrfvqbwfytuexayufvwbwuarscarw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>rwpbwwuppxeptxfxbptefpdsqqcewpfw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="barwecfqxtwutespxpfctxfuyvusevbx" Name="CenterPoint" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="wusftwddpadftfsbyuewxpwsxtppvcps" Name="CenterPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>apsbuuqaqxputbpuxxaduqevxuqawctq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartDistance">
                <Link NodeId="uutusvabqdfctquxbssurqxvpxsdrupw" Name="OutputObject" />
            </Constraint>
            <Constraint Name="EndDistance">
                <Link NodeId="rqxesuxrecbptpqqbbeprqwsbsrxysey" Name="OutputObject" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="rwpbwwuppxeptxfxbptefpdsqqcewpfw" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeBSpline3D.pypsub</PyP>
        <Uuid>exwtqvcdurudtbuaxcpuxfdedydraqwu</Uuid>
        <Name>BSpline3D</Name>
        <Enabled>True</Enabled>
        <ID>fyyvuurvrcustwarybsvwtbpyxaabdwq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">2</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.StartPoint" />
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>bcdyqcwxyspqtbspyapystwryrbuvrab</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine.StartPoint" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="fyyvuurvrcustwarybsvwtbpyxaabdwq" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>watcypsyerwwtsvaabbetvcfbdaxasee</ID>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.StartPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="bcdyqcwxyspqtbspyapystwryrbuvrab" Name="ClosestPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeBSpline3D.pypsub</PyP>
        <Uuid>exwtqvcdurudtbuaxcpuxfdedydraqwu</Uuid>
        <Name>BSpline3D</Name>
        <Enabled>True</Enabled>
        <ID>duatewxfpswutvdqbteypcscbvsqtxaw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">2</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.StartPoint" />
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>aaudetxqcqpwttqqafxberwxsrayqrvp</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine.StartPoint" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="duatewxfpswutvdqbteypcscbvsqtxaw" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>vcrscysqexwttqtfbcuvdffurrxtsefu</ID>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.EndPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="aaudetxqcqpwttqqafxberwxsrayqrvp" Name="ClosestPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>pucfufequabrteyxapxwfapwwpystqsa</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="watcypsyerwwtsvaabbetvcfbdaxasee" Name="Distance" />
                <Link NodeId="vcrscysqexwttqtfbcuvdffurrxtsefu" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>syfrqyafqapptvvxbwvpfcrwssfdyqyq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="puaepvxqpxfrtqwdyawyfxcdbpybaeaw" Name="Length" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="pucfufequabrteyxapxwfapwwpystqsa" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>uavtqyupdpwxtaxqbqcbsbcduvfrprdb</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="syfrqyafqapptvvxbwvpfcrwssfdyqyq" Name="Result" />
                <Link NodeId="txwqdpypdbsctdrfbpfyscbsyxrqfxta" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>uverwvsysecctxetarfvypvvpuvfeewv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine.EndPoint" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="fyyvuurvrcustwarybsvwtbpyxaabdwq" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>ccexcrcrddvqtafxbbvrppweyrxxbtct</ID>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.EndPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="uverwvsysecctxetarfvypvvpuvfeewv" Name="ClosestPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>ewftaqafeeestsywybcubtefafcbfqvr</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine.EndPoint" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="duatewxfpswutvdqbteypcscbvsqtxaw" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>tpvyrywvyacatbcdabyyqbspddsqvepc</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.StartPoint" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="ewftaqafeeestsywybcubtefafcbfqvr" Name="ClosestPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>cayswtubavqbtvuvbrvtwbcsrdpdwtyb</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="ccexcrcrddvqtafxbbvrppweyrxxbtct" Name="Distance" />
                <Link NodeId="tpvyrywvyacatbcdabyyqbspddsqvepc" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>qvwbypcqbadvtrvbbdadupfpvaxxsses</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="puaepvxqpxfrtqwdyawyfxcdbpybaeaw" Name="Length" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="cayswtubavqbtvuvbrvtwbcsrdpdwtyb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>yxuydxdybyrxtrdcxqyqbusfybqvaqfv</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="qvwbypcqbadvtrvbbdadupfpvaxxsses" Name="Result" />
                <Link NodeId="txwqdpypdbsctdrfbpfyscbsyxrqfxta" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByLength.pypsub</PyP>
        <Uuid>wrpyyqwbbcsbtfexaedfqpteprdrdaud</Uuid>
        <Name>DivisionPointsByLength</Name>
        <Enabled>True</Enabled>
        <ID>rawuuwstpfcattpvxtfssfftsvrdtewp</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentLength">
                <Link NodeId="puaepvxqpxfrtqwdyawyfxcdbpybaeaw" Name="Length" />
            </Constraint>
            <Constraint Name="StartLength">
                <Link NodeId="uavtqyupdpwxtaxqbqcbsbcduvfrprdb" Name="Result" />
            </Constraint>
            <Constraint Name="EndLength">
                <Link NodeId="yxuydxdybyrxtrdcxqyqbusfybqvaqfv" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPop.pypsub</PyP>
        <Uuid>rrusepauusfcteasywfvuxdqaewaxcyd</Uuid>
        <Name>ListPop</Name>
        <Enabled>True</Enabled>
        <ID>ruefvauypetqtawpxawwdrqrdftfcxay</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="rawuuwstpfcattpvxtfssfftsvrdtewp" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListBack.pypsub</PyP>
        <Uuid>fcwqqsrqtqestrddysuvxrftfxafrfwx</Uuid>
        <Name>ListBack</Name>
        <Enabled>True</Enabled>
        <ID>dbqcqrswxxpqtfbyadtvppvssbwxtpdf</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="rawuuwstpfcattpvxtfssfftsvrdtewp" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>svtbcabqduyftesabystadqeypqurtyb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="EndDistance">
                <Link NodeId="yxuydxdybyrxtrdcxqyqbusfybqvaqfv" Name="Result" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>aerepesbvevutxadadbvfvuuduburfrc</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="dbqcqrswxxpqtfbyadtvppvssbwxtpdf" Name="Element" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="svtbcabqduyftesabystadqeypqurtyb" Name="TrimmedLine.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorLess.pypsub</PyP>
        <Uuid>EB24FFA2-6ADF-47AB-82D9-BD355ABC5D99</Uuid>
        <Name>OperatorLess</Name>
        <Enabled>True</Enabled>
        <ID>vrwvdrwyabuatapxxddpctcpqcrtqydb</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="aerepesbvevutxadadbvfvuuduburfrc" Name="Distance" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="txwqdpypdbsctdrfbpfyscbsyxrqfxta" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>rxfteuabtvrytvtyyvqyquqfsdxsptfx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="yxuydxdybyrxtrdcxqyqbusfybqvaqfv" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="txwqdpypdbsctdrfbpfyscbsyxrqfxta" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeLineTrim.pypsub</PyP>
        <Uuid>ufexfetppwcbttwfyxqdaqcewydayvfq</Uuid>
        <Name>LineTrim</Name>
        <Enabled>True</Enabled>
        <ID>auuerspverdrttywavswpcecuxquqadt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="EndDistance">
                <Link NodeId="rxfteuabtvrytvtyyvqyquqfsdxsptfx" Name="Result" />
            </Constraint>
            <Constraint Name="Line">
                <Link NodeId="apsbuuqaqxputbpuxxaduqevxuqawctq" Name="TrimmedLine" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>cpvfurrwcspbtbdvbwuxfdfyqfyfrtdc</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vrwvdrwyabuatapxxddpctcpqcrtqydb" Name="LessResult" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="auuerspverdrttywavswpcecuxquqadt" Name="TrimmedLine.EndPoint" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="dbqcqrswxxpqtfbyadtvppvssbwxtpdf" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>xfpxaxrattxbtwpraacawpfetwwvdwaq</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="ruefvauypetqtawpxawwdrqrdftfcxay" Name="PopList" />
                <Link NodeId="cpvfurrwcspbtbdvbwuxfdfyqfyfrtdc" Name="OutputObject" />
                <Link NodeId="svtbcabqduyftesabystadqeypqurtyb" Name="TrimmedLine.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeClosestCurvePoint.pypsub</PyP>
        <Uuid>vcdccubutvyatpbextreewwfvwesprbf</Uuid>
        <Name>ClosestCurvePoint</Name>
        <Enabled>True</Enabled>
        <ID>uvuwpxvqwtubtbveyfcuqecpupwpdffp</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ProjectionPoint">
                <Link NodeId="xfpxaxrattxbtwpraacawpfetwwvdwaq" Name="MergedList" />
            </Constraint>
            <Constraint Name="Curve">
                <Link NodeId="fyyvuurvrcustwarybsvwtbpyxaabdwq" Name="BSpline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>seqapbcsppfxtfdvyerscrspyybpdtes</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vvwssfettcaatabcbqxtdytptxxwbdat" Name="IsValue2" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="uftesqvadewytceqyrdywpxwqdxxqeyv" Name="ClosestPoint" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="uvuwpxvqwtubtbveyfcuqecpupwpdffp" Name="ClosestPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>ruuaaetxsybatvccaprcuwvbseputvvq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="seqapbcsppfxtfdvyerscrspyybpdtes" Name="OutputObject" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="sqcdbxdqptbttdwsbfwrwtptavtpbuda" Name="Edge.EndPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>utudwyvpcwxttpbexbatcryvxfppcvru</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="qryxerdyeuyrtcueyuaswrxatfdfwwfe" Name="Rectangle" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="ruuaaetxsybatvccaprcuwvbseputvvq" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\ObjectAccess\NodeGetVertex.pypsub</PyP>
        <Uuid>cqutsqwfxveetscwxxtpeddvtwvxyspv</Uuid>
        <Name>GetVertex</Name>
        <Enabled>True</Enabled>
        <ID>wwvqvpytuxqftadcbbqecbbyfydbqedb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index" ListState="2">
                <Link NodeId="pscerfpyctbetfwexaybqsttfpfapsra" Name="Numbers" />
            </Constraint>
            <Constraint Name="Object" ListState="1">
                <Link NodeId="utudwyvpcwxttpbexbatcryvxfppcvru" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>bbpfrtasrxvbtxsdbababdteprptwtwd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Closed">True</DefaultValue>
            <DefaultValue Name="PointCount">0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points" ListState="2">
                <Link NodeId="wwvqvpytuxqftadcbbqecbbyfydbqedb" Name="Vertex" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>tdrprvvuduactdsdawxqebsrcvsdtequ</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="bbpfrtasrxvbtxsdbababdteprptwtwd" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>vxsrddwqwdvctacxbaqedbwfpdswrpxw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tdrprvvuduactdsdawxqebsrcvsdtequ" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>fcrvdfquyvaptftsxddfwqbeqbypavea</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Y">-609.6</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="ftdudepycwxctafyxtptcctstspsfcxr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>xrfpfeqcdyvftvwwaustwxccfrwypvqx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="ftdudepycwxctafyxtptcctstspsfcxr" Name="Length" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="qveutxvqyfqstwxyavtcqtpwceawacsc" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>svqbpadvudfttrxsabvrppdrruqtesra</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="qveutxvqyfqstwxyavtcqtpwceawacsc" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="cyxstufyvswbtycxyvdybpueeefcdqsa" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>favsywswapsptyytyuvpvpuxefuxepys</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Y">
                <Link NodeId="svqbpadvudfttrxsabvrppdrruqtesra" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>qssxydadryubtwcyyerfcfuryatrawad</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Y">609.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>svxcbqudtdqutpusapewdtweatqueuxf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="csbctpcvespetrpabuysrtqtvfycxtuf" Name="Length" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="qssxydadryubtwcyyerfcfuryatrawad" Name="Y" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>rawbwdpsxawqtdewxcqteaydssatsfba</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="earvbxccexqytdbbbddstrbfbcyeaxcx" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="cyxstufyvswbtycxyvdybpueeefcdqsa" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>yydupuqrevbttesxawfqprtfuxpydptb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="csbctpcvespetrpabuysrtqtvfycxtuf" Name="Length" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="rawbwdpsxawqtdewxcqteaydssatsfba" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>frfdrbacberstretbxuwsvtwpcpudsqc</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="csbctpcvespetrpabuysrtqtvfycxtuf" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="ftdudepycwxctafyxtptcctstspsfcxr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>uvxuafcssbdbtwdraxtpaqxurutxqabu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="frfdrbacberstretbxuwsvtwpcpudsqc" Name="Result" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="earvbxccexqytdbbbddstrbfbcyeaxcx" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>yrasqxrrtacytacbybucaqexdbrfpfyf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Y">-609.6</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="frfdrbacberstretbxuwsvtwpcpudsqc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolygon3D.pypsub</PyP>
        <Uuid>xrbbpeqcfbqetqtfxeeqvsqvrvpsqrat</Uuid>
        <Name>Polygon3D</Name>
        <Enabled>True</Enabled>
        <ID>tyssypufppvttbfwxwrptxtpdqfxqbbf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">8</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="fcrvdfquyvaptftsxddfwqbeqbypavea" Name="Point" />
                <Link NodeId="xrfpfeqcdyvftvwwaustwxccfrwypvqx" Name="Point" />
                <Link NodeId="favsywswapsptyytyuvpvpuxefuxepys" Name="Point" />
                <Link NodeId="qssxydadryubtwcyyerfcfuryatrawad" Name="Point" />
                <Link NodeId="svxcbqudtdqutpusapewdtweatqueuxf" Name="Point" />
                <Link NodeId="yydupuqrevbttesxawfqprtfuxpydptb" Name="Point" />
                <Link NodeId="uvxuafcssbdbtwdraxtpaqxurutxqabu" Name="Point" />
                <Link NodeId="yrasqxrrtacytacbybucaqexdbrfpfyf" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>vybbfbcedreutyuwxdsesayrqvfttvdu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Closed">True</DefaultValue>
            <DefaultValue Name="PointCount">8</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="tyssypufppvttbfwxwrptxtpdqfxqbbf" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DInYZ.pypsub</PyP>
        <Uuid>cefscyfyecxbtfufyypqepycubxfxdtc</Uuid>
        <Name>Plane3DInYZ</Name>
        <Enabled>True</Enabled>
        <ID>xatwqwxtwtwetdasbrsbpxxctfcwttve</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="PlacementPoint">
                <Link NodeId="qssxydadryubtwcyyerfcfuryatrawad" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMirrorByPlane.pypsub</PyP>
        <Uuid>bqdfudrsqpwvtyysbtaqcbdrqxqsfacc</Uuid>
        <Name>MirrorByPlane</Name>
        <Enabled>True</Enabled>
        <ID>ttwqfbycwryxtvavyrwxpacuvqfprstd</ID>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectToMirror">
                <Link NodeId="vybbfbcedreutyuwxdsesayrqvfttvdu" Name="Polyline" />
            </Constraint>
            <Constraint Name="MirrorPlane">
                <Link NodeId="xatwqwxtwtwetdasbrsbpxxctfcwttve" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>rbcxrrdtaypstrxbxdvuyawtysxsfqtb</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="brdvyvqyvvvettxxacyvcpvwpcaxsfcv" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="ttwqfbycwryxtvavyrwxpacuvqfprstd" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="vybbfbcedreutyuwxdsesayrqvfttvdu" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListExpand.pypsub</PyP>
        <Uuid>uueyacqeutrxtxdfasbyddysfxsfubcx</Uuid>
        <Name>ListExpand</Name>
        <Enabled>True</Enabled>
        <ID>fxdpfxyvtxaftyyvbwrawcfreabybdwu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Count">
                <Link NodeId="vxsrddwqwdvctacxbaqedbwfpdswrpxw" Name="Result" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="rbcxrrdtaypstrxbxdvuyawtysxsfqtb" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>cayrbydsqprqtpyxxrxurbwxywquetaf</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="xuprdesyxwppteaqxweypdsyxqyecbtu" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="ttwqfbycwryxtvavyrwxpacuvqfprstd" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="vybbfbcedreutyuwxdsesayrqvfttvdu" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>euavuprfdyyptbuexcrsywcastupafpu</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="fxdpfxyvtxaftyyvbwrawcfreabybdwu" Name="ExpandedList" />
                <Link NodeId="cayrbydsqprqtpyxxrxurbwxywquetaf" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>uxqvfbtssqprtbaxxfbeyxfadrsdduxf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="XYReferencePoint">Point3D(0.0, 0.0, -304.8)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="euavuprfdyyptbuexcrsywcastupafpu" Name="MergedList" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="bbpfrtasrxvbtxsdbababdteprptwtwd" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>tayuauxcvrsqtfadyebrvqrppbufcyxq</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uaysyrfbecpqtpttawpburbqcatctvru" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="uxqvfbtssqprtbaxxfbeyxfadrsdduxf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>sbvdcxueddbytwwsaqvyywpxturtuapq</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="tatrabbwsaqetcepbuyauuyatbcpdbqb" Name="Object" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="tayuauxcvrsqtfadyebrvqrppbufcyxq" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>fuqpyctswywcttcexvxcfpcavaxaqbvx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="watcypsyerwwtsvaabbetvcfbdaxasee" Name="Distance" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="uavtqyupdpwxtaxqbqcbsbcduvfrprdb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>xxsrvtecebattpbbaaxubufdcbxbebee</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">from math import floor
from fractions import Fraction

def function_to_execute(length):    # add the parameter here
    """ implement the script code here """

    return feet_and_inches(length/25.4)
                
                
def convert(n):
    denominator = 8
    feet, r = int(floor(n) / 12), n % 12
    inches  = int(floor(r))
    numer   = int(round(denominator * (r - inches)))
    if numer == denominator:
        inches += 1
        numer = 0
        
    if inches == 12:
        feet += 1
        inches = 0
     
    return feet, inches, Fraction(numer, denominator)
 
def show_inches(inches, fractions):
     
    if inches and fractions:
        return str(inches) + ' ' + str(fractions) + chr(34)
    elif inches or fractions: 
        return str(inches or fractions) + chr(34)
    else: return '0' + chr(34)
 
def feet_and_inches(n):
 
    def pluralize_feet(ft):
        if not ft:
            return ''
        else:
            return str(ft) + chr(39)
     
    if not n:
        return "0" + chr(39)
    else:
        feet, inches, fractions = convert(n)
        ft = pluralize_feet(feet)
        i  = show_inches(inches, fractions)
        return ft + (ft and i and '-') + i</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="fuqpyctswywcttcexvxcfpcavaxaqbvx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>taadwpurdfbttfeaaetvurfcsssrcfqw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="vcrscysqexwttqtfbcuvdffurrxtsefu" Name="Distance" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="uavtqyupdpwxtaxqbqcbsbcduvfrprdb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>sfqdpauqrufutbqtytbbtyeacbcpufwv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="xxsrvtecebattpbbaaxubufdcbxbebee" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="taadwpurdfbttfeaaetvurfcsssrcfqw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>qctfuuufvduetsvxxuawaubcccqvdyyd</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="yxuydxdybyrxtrdcxqyqbusfybqvaqfv" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="ccexcrcrddvqtafxbbvrppweyrxxbtct" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>qypbcfurdvuvtrxtaavreadvrypwqeac</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="sfqdpauqrufutbqtytbbtyeacbcpufwv" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="qctfuuufvduetsvxxuawaubcccqvdyyd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>yrpxyqcqrexxtepraftpcxyrfebyatct</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="yxuydxdybyrxtrdcxqyqbusfybqvaqfv" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="tpvyrywvyacatbcdabyyqbspddsqvepc" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>axbdsracdypyturyxvvfpsxdsavcacab</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="qypbcfurdvuvtrxtaavreadvrypwqeac" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="yrpxyqcqrexxtepraftpcxyrfebyatct" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPop.pypsub</PyP>
        <Uuid>rrusepauusfcteasywfvuxdqaewaxcyd</Uuid>
        <Name>ListPop</Name>
        <Enabled>True</Enabled>
        <ID>wfxvabcuypwdtcxtxxuedeyvarwswqbs</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="seqapbcsppfxtfdvyerscrspyybpdtes" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPopFront.pypsub</PyP>
        <Uuid>919f89c5-e560-48f4-8925-d2f8c78fb3e4</Uuid>
        <Name>ListPopFront</Name>
        <Enabled>True</Enabled>
        <ID>autyvwxyavsttqfpybxeaybqqxyycbat</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="seqapbcsppfxtfdvyerscrspyybpdtes" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeGetPointDistance.pypsub</PyP>
        <Uuid>2bb0c3aa-6be7-4353-975a-8e6b09c1326a</Uuid>
        <Name>GetPointDistance</Name>
        <Enabled>True</Enabled>
        <ID>eqyqdrxvawtwtsfwarcuadwtccyaqurd</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FirstPoint">
                <Link NodeId="wfxvabcuypwdtcxtxxuedeyvarwswqbs" Name="PopList" />
            </Constraint>
            <Constraint Name="SecondPoint">
                <Link NodeId="autyvwxyavsttqfpybxeaybqqxyycbat" Name="PopList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ewfftbwxyaddtqbpycascdtuwuxdxpvq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="axbdsracdypyturyxvvfpsxdsavcacab" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="eqyqdrxvawtwtsfwarcuadwtccyaqurd" Name="Distance" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>wqtyqdfpyudqtptxyweapfuvueypaesp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="wfxvabcuypwdtcxtxxuedeyvarwswqbs" Name="PopList" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="autyvwxyavsttqfpybxeaybqqxyycbat" Name="PopList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeObjectCenterPoint.pypsub</PyP>
        <Uuid>etbapwvreysvtrqpysucqptsvbruetda</Uuid>
        <Name>ObjectCenterPoint</Name>
        <Enabled>True</Enabled>
        <ID>evqpeefpwydctaxfapswedrpaeetddpe</ID>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="wqtyqdfpyudqtptxyweapfuvueypaesp" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Palettes\Layout\NodeTextProperty.pypsub</PyP>
        <Uuid>68809AAE-4CAA-4380-9E0D-0B40DB872C5C</Uuid>
        <Name>TextProperty</Name>
        <Enabled>True</Enabled>
        <ID>psypaqvrqubptrtvbevxsrvtaddbyptx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Alignment">1017</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>ycvqdauuedeetvtfxqqbdtafxuvqtcbe</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="ewfftbwxyaddtqbpycascdtuwuxdxpvq" Name="Result" />
            </Constraint>
            <Constraint Name="RefPoint">
                <Link NodeId="evqpeefpwydctaxfapswedrpaeetddpe" Name="CenterPoint" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="psypaqvrqubptrtvbevxsrvtaddbyptx" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Palettes\Layout\NodeTextProperty.pypsub</PyP>
        <Uuid>68809AAE-4CAA-4380-9E0D-0B40DB872C5C</Uuid>
        <Name>TextProperty</Name>
        <Enabled>True</Enabled>
        <ID>fepfdxyxpsyrtppbxcpptssyyeqaupte</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Alignment">1015</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>qvrbqyxuvxyftrqfxrvupxsxwwuetytf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="axbdsracdypyturyxvvfpsxdsavcacab" Name="Result" />
            </Constraint>
            <Constraint Name="RefPoint">
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.StartPoint" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="fepfdxyxpsyrtppbxcpptssyyeqaupte" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Palettes\Layout\NodeTextProperty.pypsub</PyP>
        <Uuid>68809AAE-4CAA-4380-9E0D-0B40DB872C5C</Uuid>
        <Name>TextProperty</Name>
        <Enabled>True</Enabled>
        <ID>wacxvyuexpwqtaqbafyqesydseyfccyt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Alignment">1017</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>urpeftbwvscxtfxvaatfpydexbteptus</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="qypbcfurdvuvtrxtaavreadvrypwqeac" Name="Result" />
            </Constraint>
            <Constraint Name="RefPoint">
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.EndPoint" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="wacxvyuexpwqtaqbafyqesydseyfccyt" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>sfucecvvsqpdtetebfqpdbsecafrvxre</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="xxsrvtecebattpbbaaxubufdcbxbebee" Name="Result" />
            </Constraint>
            <Constraint Name="RefPoint">
                <Link NodeId="xqsaefrywqqtttcpxdcwbsqcbxstwssr" Name="Edge.StartPoint" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="wacxvyuexpwqtaqbafyqesydseyfccyt" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>uxvqdrftcxxttdppbywvdrusaxeccpsx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="sfqdpauqrufutbqtytbbtyeacbcpufwv" Name="Result" />
            </Constraint>
            <Constraint Name="RefPoint">
                <Link NodeId="fvccbcsauswstsyeaturfdpycvstrbqq" Name="Edge.EndPoint" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="fepfdxyxpsyrtppbxcpptssyyeqaupte" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>bxvsyswaxtsctrxvxdatbuapyusaqury</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uaysyrfbecpqtpttawpburbqcatctvru" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="ycvqdauuedeetvtfxqqbdtafxuvqtcbe" Name="TextElement" />
                <Link NodeId="qvrbqyxuvxyftrqfxrvupxsxwwuetytf" Name="TextElement" />
                <Link NodeId="urpeftbwvscxtfxvaatfpydexbteptus" Name="TextElement" />
                <Link NodeId="sfucecvvsqpdtetebfqpdbsecafrvxre" Name="TextElement" />
                <Link NodeId="uxvqdrftcxxttdppbywvdrusaxeccpsx" Name="TextElement" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>