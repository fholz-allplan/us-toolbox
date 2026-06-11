<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="5" Text="Tab name">
            <Expander TextId="21" Text="Anchor">
                <Node ID="rwwuyrbecwxdtdyaxtfsqredsqexfeef" />
                <Node ID="bsevqpqdpawxtsywyceescbtsqccqpqw" />
                <Node ID="secxcrwqytdftvqtysdftxrrtdxfbbvw" />
                <Node ID="fqwbbpwfqupetfpsaepcfaedsvrcuybq" />
                <Node ID="wbrqupbftxcvtebpbrevvtrecpxbysea" />
                <Node ID="rsevwpwcsfsrtusfyceadxdybrqbvcry" />
            </Expander>
            <Expander TextId="22" Text="Recess cup">
                <Node ID="crwpxexbrdabtpcwbwyautfarcbyceca" />
                <Node ID="rpvttxcdauuctuvtxfyqcpwtswqrtvyx" />
                <Node ID="aaqedydrpepatvyyxaesdtfcedfybpqt" />
                <Node ID="xbtssecpstfftvduaxpvxrarrctwdwxa" />
            </Expander>
            <Expander TextId="23" Text="Anchor position">
                <Node ID="arqwedcwabrytfbpybpxypqeuptffdxr" />
            </Expander>
        </Tab>
    </PropertyPalette>
    <Script>
        <Name>NodeScript.py</Name>
        <Title>NodeScript</Title>
        <Version>2.0.0</Version>
        <VSPlacementPointInput>True</VSPlacementPointInput>
        <VSMultiPlacement>True</VSMultiPlacement>
        <Interactor>True</Interactor>
        <ReadLastInput>True</ReadLastInput>
        <SubElements>Utility anchors.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;width</Name>
        <Enabled>True</Enabled>
        <ID>rwwuyrbecwxdtdyaxtfsqredsqexfeef</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Width">177.8</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;height</Name>
        <Enabled>True</Enabled>
        <ID>bsevqpqdpawxtsywyceescbtsqccqpqw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Height">127.0</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;diameter</Name>
        <Enabled>True</Enabled>
        <ID>secxcrwqytdftvqtysdftxrrtdxfbbvw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Diameter">17.0434</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;foot diameter</Name>
        <Enabled>True</Enabled>
        <ID>fqwbbpwfqupetfpsaepcfaedsvrcuybq</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Foot diameter">38.1</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;radius</Name>
        <Enabled>True</Enabled>
        <ID>wbrqupbftxcvtebpbrevvtrecpxbysea</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Radius">25.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;anchor recess</Name>
        <Enabled>True</Enabled>
        <ID>arqwedcwabrytfbpybpxypqeuptffdxr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Anchor recess depth">25.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>wyctubvsaqcdtyfexuwxafvvfrdqsdyx</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="fqwbbpwfqupetfpsaepcfaedsvrcuybq" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeNGon3D.pypsub</PyP>
        <Uuid>drxsddfupqdwtytybsfqdvdqqwpcepvw</Uuid>
        <Name>NGon3D</Name>
        <Enabled>True</Enabled>
        <ID>sbsxxxrcqxpptstbaubwvxexvcfrwxpf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CornerPointCount">12</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="wyctubvsaqcdtyfexuwxafvvfrdqsdyx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>xedwtdybcpdetuydarwpftrqyavyfvqp</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="rwwuyrbecwxdtdyaxtfsqredsqexfeef" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>sfxpbryaqxeytexwbbpywyfuwawdcrca</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xedwtdybcpdetuydarwpftrqyavyfvqp" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>tqqrfeycqafftbdtyrdbpwfcyxewdatu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="sfxpbryaqxeytexwbbpywyfuwawdcrca" Name="Result" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="bsevqpqdpawxtsywyceescbtsqccqpqw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>eqyfdqsaauwctrrdafctxdfvxtytbrvc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wbrqupbftxcvtebpbrevvtrecpxbysea" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>ubvqryfpsdsdtydfxpftesdvuvcutxfu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Y">
                <Link NodeId="eqyfdqsaauwctrrdafctxdfvxtytbrvc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>vtpfeyeyuexxtabsacvecuqedsdbecfs</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="xedwtdybcpdetuydarwpftrqyavyfvqp" Name="Result" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="bsevqpqdpawxtsywyceescbtsqccqpqw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodePolyline3D.pypsub</PyP>
        <Uuid>qavyfbpysxvrtfsxycrwpwwveuyffrxf</Uuid>
        <Name>Polyline3D</Name>
        <Enabled>True</Enabled>
        <ID>wxxrpdpvretstqytyqrdqcwsfabvsqvv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PointCount">3</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Points">
                <Link NodeId="tqqrfeycqafftbdtyrdbpwfcyxewdatu" Name="Point" />
                <Link NodeId="ubvqryfpsdsdtydfxpftesdvuvcutxfu" Name="Point" />
                <Link NodeId="vtpfeyeyuexxtabsacvecuqedsdbecfs" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodePolyCurveFillet.pypsub</PyP>
        <Uuid>8693EC5A-7BDC-4464-AE9C-CCCC5C4DF102</Uuid>
        <Name>PolyCurveFillet</Name>
        <Enabled>True</Enabled>
        <ID>usxxwbdwfspstbpcaefucscfayyuwvqv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="FilletRadius">
                <Link NodeId="wbrqupbftxcvtebpbrevvtrecpxbysea" Name="Length" />
            </Constraint>
            <Constraint Name="PolyCurve">
                <Link NodeId="wxxrpdpvretstqytyqrdqcwsfabvsqvv" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurveTools\NodeCurveReverse.pypsub</PyP>
        <Uuid>40b7fdbb-deda-4baf-a9ef-434ea17810f6</Uuid>
        <Name>CurveReverse</Name>
        <Enabled>True</Enabled>
        <ID>creupataryastqprasqduxuuvrauerqf</ID>
        <Constraints>
            <Constraint Name="Curve">
                <Link NodeId="usxxwbdwfspstbpcaefucscfayyuwvqv" Name="Path" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByLength.pypsub</PyP>
        <Uuid>wrpyyqwbbcsbtfexaedfqpteprdrdaud</Uuid>
        <Name>DivisionPointsByLength</Name>
        <Enabled>True</Enabled>
        <ID>svttqstqfqsvtwxfarwteyftqwfwbrsw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="SegmentLength">30175.2</DefaultValue>
            <DefaultValue Name="StartLength">12.7</DefaultValue>
            <DefaultValue Name="EndLength">25.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="wxxrpdpvretstqytyqrdqcwsfabvsqvv" Name="Polyline" />
                <Link NodeId="creupataryastqprasqduxuuvrauerqf" Name="ReversedCurve" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>vxxubsuedtqqtsqvaespvpxvsputtxep</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="wxxrpdpvretstqytyqrdqcwsfabvsqvv" Name="Polyline.StartPoint" />
                <Link NodeId="creupataryastqprasqduxuuvrauerqf" Name="ReversedCurve.StartPoint" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="svttqstqfqsvtwxfarwteyftqwfwbrsw" Name="Points" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>pewupabxyaqctatwyvpawequctbrwftc</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="sbsxxxrcqxpptstbaubwvxexvcfrwxpf" Name="NGon" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="vxxubsuedtqqtsqvaespvpxvsputtxep" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>bqwscywssuqstcryxbxspuxptufwtaua</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="secxcrwqytdftvqtysdftxrrtdxfbbvw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeNGon3D.pypsub</PyP>
        <Uuid>drxsddfupqdwtytybsfqdvdqqwpcepvw</Uuid>
        <Name>NGon3D</Name>
        <Enabled>True</Enabled>
        <ID>ufqcffqqwddytpuvyyxcfyasysdeayte</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CornerPointCount">8</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="bqwscywssuqstcryxbxspuxptufwtaua" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSweepXYSection.pypsub</PyP>
        <Uuid>ebdpdpbyssebtxrtacrfbafcpwxbedvw</Uuid>
        <Name>SweepXYSection</Name>
        <Enabled>True</Enabled>
        <ID>qcvfqtsbwbxttsybbqwurrxttawfbabx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XYObjectsToSweep">
                <Link NodeId="ufqcffqqwddytpuvyyxcfyasysdeayte" Name="NGon" />
            </Constraint>
            <Constraint Name="Path">
                <Link NodeId="usxxwbdwfspstbpcaefucscfayyuwvqv" Name="Path" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>qpbsssuuqbxstqrrxfdrqcywpevabbbb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo
def function_to_execute(geo): 
    approx = AllplanGeo.ApproximationSettings(AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.001)    
    err, object = AllplanGeo.CreatePolyhedron(geo, approx)
    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="qcvfqtsbwbxttsybbqwurrxttawfbabx" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>beerdxpvdrastxctayfcuswbrywaveyv</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="pewupabxyaqctatwyvpawequctbrwftc" Name="Object" />
                <Link NodeId="qpbsssuuqbxstqrrxfdrqcywpevabbbb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>cwqeyaysefcctaapywxcbvsxaqfxtxaw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="XAngle">270.0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="beerdxpvdrastxctayfcuswbrywaveyv" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>ybqserdetdpptcefacbtxvxbvqbwrsuw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(0.0, 0.0, 25.4)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="cwqeyaysefcctaapywxcbvsxaqfxtxaw" Name="Objects" />
            </Constraint>
            <Constraint Name="FromPoint.Z">
                <Link NodeId="arqwedcwabrytfbpybpxypqeuptffdxr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>rsevwpwcsfsrtusfyceadxdybrqbvcry</ID>
        <DefaultValues>
            <DefaultValue Name="Layer" Visible="false" />
            <DefaultValue Name="Pen" Visible="false" />
            <DefaultValue Name="PenByLayer" Visible="false" />
            <DefaultValue Name="Stroke" Visible="false" />
            <DefaultValue Name="StrokeByLayer" Visible="false" />
            <DefaultValue Name="Color">16</DefaultValue>
            <DefaultValue Name="ColorByLayer" Visible="false" />
            <DefaultValue Name="UseHelpConstruction" Visible="false" />
            <DefaultValue Name="Surface" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="ybqserdetdpptcefacbtxvxbvqbwrsuw" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;recess length</Name>
        <Enabled>True</Enabled>
        <ID>crwpxexbrdabtpcwbwyautfarcbyceca</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Length">228.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;recess width</Name>
        <Enabled>True</Enabled>
        <ID>rpvttxcdauuctuvtxfyqcpwtswqrtvyx</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Width">76.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;recess depth</Name>
        <Enabled>True</Enabled>
        <ID>aaqedydrpepatvyyxaesdtfcedfybpqt</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Depth">76.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>pubwvctcuvsxtautyfweeqyvexqtqduu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Length">25.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>twqaarrtbwxvtyqqyrwvucbytwetyvdy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="crwpxexbrdabtpcwbwyautfarcbyceca" Name="Length" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="pubwvctcuvsxtautyfweeqyvexqtqduu" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>btxxereauqxdtbvybbsufqsbfcssfree</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="rpvttxcdauuctuvtxfyqcpwtswqrtvyx" Name="Length" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="pubwvctcuvsxtautyfweeqyvexqtqduu" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>efpsbctpssaytdtxbfrqccyrduytfsyw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="aaqedydrpepatvyyxaesdtfcedfybpqt" Name="Length" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="pubwvctcuvsxtautyfweeqyvexqtqduu" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>safvybdccatftfwsawvbsaeceprtebxa</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="efpsbctpssaytdtxbfrqccyrduytfsyw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSphere.pypsub</PyP>
        <Uuid>wxaxaqebvqxwtqttybwqecarxarptftd</Uuid>
        <Name>Sphere</Name>
        <Enabled>True</Enabled>
        <ID>suydyduqbdpdtyudartabdqecffybxtx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Radius">12.7</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>rwxfufweaqrvtsswbqdpaccsqrpvwatq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo
def function_to_execute(geo): 
    approx = AllplanGeo.ApproximationSettings(AllplanGeo.eApproximationSettingsType.ASET_BREP_TESSELATION, 0.1)    
    err, object = AllplanGeo.CreatePolyhedron(geo, approx)
    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="suydyduqbdpdtyudartabdqecffybxtx" Name="Sphere" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>xbdyssyaerfdtprbbaftddpuerwebwcf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Length">609.6</DefaultValue>
            <DefaultValue Name="Width">609.6</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>utrcqxtvvcbqttdrbrrpusyedaeqvtxe</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="rwxfufweaqrvtsswbqdpaccsqrpvwatq" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="xbdyssyaerfdtprbbaftddpuerwebwcf" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeScale.pypsub</PyP>
        <Uuid>awcxprxeurudtpdfyruxaevxdxpwqxpy</Uuid>
        <Name>Scale</Name>
        <Enabled>True</Enabled>
        <ID>bfyassqvetxdtyvxacxerctpauduxfts</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XFactor">
                <Link NodeId="twqaarrtbwxvtyqqyrwvucbytwetyvdy" Name="Result" />
            </Constraint>
            <Constraint Name="YFactor">
                <Link NodeId="btxxereauqxdtbvybbsufqsbfcssfree" Name="Result" />
            </Constraint>
            <Constraint Name="ZFactor">
                <Link NodeId="safvybdccatftfwsawvbsaeceprtebxa" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToScale">
                <Link NodeId="utrcqxtvvcbqttdrbrrpusyedaeqvtxe" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>wqruxqwwcadrtrdbabeufsutywadqatf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ZAngle">90.0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="bfyassqvetxdtyvxacxerctpauduxfts" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>xbtssecpstfftvduaxpvxrarrctwdwxa</ID>
        <DefaultValues>
            <DefaultValue Name="Layer" Visible="false" />
            <DefaultValue Name="Pen" Visible="false" />
            <DefaultValue Name="PenByLayer" Visible="false" />
            <DefaultValue Name="Stroke" Visible="false" />
            <DefaultValue Name="StrokeByLayer" Visible="false" />
            <DefaultValue Name="Color">1</DefaultValue>
            <DefaultValue Name="ColorByLayer" Visible="false" />
            <DefaultValue Name="UseHelpConstruction" Visible="false" />
            <DefaultValue Name="Surface" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="wqruxqwwcadrtrdbabeufsutywadqatf" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>wawepbtarpeatcswavbtcduvxcusrufa</ID>
        <Visible>False</Visible>
    </SubElement>
</Element>