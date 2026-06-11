<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="17" Text="Tab name">
            <Expander TextId="14" Text="Pipe">
                <Node ID="drbaxwdatyyttpesyecfddeqqyuwtbav" />
                <Node ID="ceyrufvwtxcwtbaaybwaraaesdtstted" />
                <Node ID="teqrsdbsqqbftqruxprwwsvrxqwxayty" />
                <Node ID="uecfcruuubyatyuvbvcqqerqqfrcqbvr" />
                <Node ID="svwtcdrrbbbftbfsxttycwpstqvuaxdd" />
                <Node ID="cbbedecbtqpptracyfudypepewptfwsq" />
                <Node ID="aaduaadfquaxtdwrapqrsctvwfafbauc" />
                <Node ID="prdtqxreupestberaarpurtxddrdvstv" />
            </Expander>
            <Expander TextId="15" Text="Boot">
                <Node ID="byasxcervwqftdutyvuteabufyxbpctr" />
                <Node ID="abpspqwuvaacteyqbspuvdfbevyvtura" />
                <Node ID="vcauwpsxydpdttxwxsuabybavdwrdwqv" />
                <Node ID="ceudwrwxpuectqevbcrxdbfwfxpbyqye" />
            </Expander>
            <Expander TextId="16" Text="Cut pipe end">
                <Node ID="spefxfpxucvdtadsayxacxcdvswstyfv" />
                <Node ID="svpyrffqtuvatvywbaqpfxyyytbsedvd" />
                <Node ID="veadxcetsdcbtfctydyqbqwsysaecrpb" />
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
        <SubElements>Pipe and boot.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeDoubleInput.pypsub</PyP>
        <Uuid>50abcd26-a099-4589-b320-87a44d46e4de</Uuid>
        <Name>Double Input</Name>
        <Enabled>True</Enabled>
        <ID>saxfwerbrarbtvdeatsfbtrwxfeppvry</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;wide mouth</Name>
        <Enabled>True</Enabled>
        <ID>uecfcruuubyatyuvbvcqqerqqfrcqbvr</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Wide mouth">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;pipe diameter</Name>
        <Enabled>True</Enabled>
        <ID>ceyrufvwtxcwtbaaybwaraaesdtstted</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Diameter">609.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>qcvdfverwstutdvsarudftrfbpefqqaw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value2">25.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="ceyrufvwtxcwtbaaybwaraaesdtstted" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>Length Input</Name>
        <Enabled>True</Enabled>
        <ID>svwtcdrrbbbftbfsxttycwpstqvuaxdd</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Width">1524.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Min">
                <Link NodeId="qcvdfverwstutdvsarudftrfbpefqqaw" Name="Result" />
            </Constraint>
            <Constraint Name="IsEnabled">
                <Link NodeId="uecfcruuubyatyuvbvcqqerqqfrcqbvr" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>ecdyrtfywqtytqeuxpwuqpdudbdvqvax</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="svwtcdrrbbbftbfsxttycwpstqvuaxdd" Name="Length" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="ceyrufvwtxcwtbaaybwaraaesdtstted" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>sswfeaewstxetvwqypawfxtqarpdsyyr</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ecdyrtfywqtytqeuxpwuqpdudbdvqvax" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>ycdstupwquxptrdtauqyweubfdutxqrs</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ceyrufvwtxcwtbaaybwaraaesdtstted" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;wall thickness</Name>
        <Enabled>True</Enabled>
        <ID>teqrsdbsqqbftqruxprwwsvrxqwxayty</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Wall thickness">76.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>epyfpcvvrxeftcwfbqausyvqyufardax</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="teqrsdbsqqbftqruxprwwsvrxqwxayty" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;pipe length</Name>
        <Enabled>True</Enabled>
        <ID>cbbedecbtqpptracyfudypepewptfwsq</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Pipe length">609.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>atfvafuwyfbptqatxqqscbwdrsqbsqye</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(304.8, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="epyfpcvvrxeftcwfbqausyvqyufardax" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="cbbedecbtqpptracyfudypepewptfwsq" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Plane\NodePlane3DInXZ.pypsub</PyP>
        <Uuid>wxbccvquttqdtdeearecafaxaqwbyysx</Uuid>
        <Name>Plane3DInXZ</Name>
        <Enabled>True</Enabled>
        <ID>qepbrawvbwwatyfaywcaayvdwcfqfdvd</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeCutBRepWithPlane.pypsub</PyP>
        <Uuid>edsaryxfbqsfteceyuydydyeydaxvprd</Uuid>
        <Name>CutBRepWithPlane</Name>
        <Enabled>True</Enabled>
        <ID>ycbbpeqvbrbutvtcyufcufswbvqtsvdb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="BRep">
                <Link NodeId="atfvafuwyfbptqatxqqscbwdrsqbsqye" Name="Cylinder" />
            </Constraint>
            <Constraint Name="Plane">
                <Link NodeId="qepbrawvbwwatyfaywcaayvdwcfqfdvd" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>eyydtrupbfsutcaybrqbaepubxfaqvcp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ToPoint">Point3D(0.0, 457.2, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="ycbbpeqvbrbutvtcyufcufswbvqtsvdb" Name="BRepAbove" />
            </Constraint>
            <Constraint Name="ToPoint.Y">
                <Link NodeId="sswfeaewstxetvwqypawfxtqarpdsyyr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>cedsqbqddayytvxwxxrpybtssawsuwdx</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="epyfpcvvrxeftcwfbqausyvqyufardax" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>xqyqbbecsbcetfrdaadvpeufdexysccv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointZPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="cbbedecbtqpptracyfudypepewptfwsq" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="ecdyrtfywqtytqeuxpwuqpdudbdvqvax" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="cedsqbqddayytvxwxxrpybtssawsuwdx" Name="Result" />
            </Constraint>
            <Constraint Name="PlacementPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>dtapccvqstubtyafybvcpfybcsftxyqd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(0.0, 457.2, 0.0)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="ycbbpeqvbrbutvtcyufcufswbvqtsvdb" Name="BRepBelow" />
            </Constraint>
            <Constraint Name="FromPoint.Y">
                <Link NodeId="sswfeaewstxetvwqypawfxtqarpdsyyr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>adcwwvtucbystqxvxptuycwwxubcebcp</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="eyydtrupbfsutcaybrqbaepubxfaqvcp" Name="Objects" />
                <Link NodeId="xqyqbbecsbcetfrdaadvpeufdexysccv" Name="Box" />
                <Link NodeId="dtapccvqstubtyafybvcpfybcsftxyqd" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>pvxxyucwrbyctbtdxaycewdfdsvqfbfw</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uecfcruuubyatyuvbvcqqerqqfrcqbvr" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="adcwwvtucbystqxvxptuycwwxubcebcp" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="atfvafuwyfbptqatxqqscbwdrsqbsqye" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorNot.pypsub</PyP>
        <Uuid>02226CAE-72BC-49C8-8D84-C13F5ED57970</Uuid>
        <Name>OperatorNot</Name>
        <Enabled>True</Enabled>
        <ID>vvtfdqdwfwqftettxtbetbduwffuewca</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uecfcruuubyatyuvbvcqqerqqfrcqbvr" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;cut pipe</Name>
        <Enabled>True</Enabled>
        <ID>spefxfpxucvdtadsayxacxcdvswstyfv</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Cut pipe end">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorAnd.pypsub</PyP>
        <Uuid>180CDB6E-43AD-4924-8F58-903721C4FB6D</Uuid>
        <Name>OperatorAnd</Name>
        <Enabled>True</Enabled>
        <ID>fuuyvyqcvrdstsbbadqpstcdafwyctsy</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="vvtfdqdwfwqftettxtbetbduwffuewca" Name="NotValue" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="spefxfpxucvdtadsayxacxcdvswstyfv" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;cut depth</Name>
        <Enabled>True</Enabled>
        <ID>svpyrffqtuvatvywbaqpfxyyytbsedvd</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Cut depth">152.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsEnabled">
                <Link NodeId="uecfcruuubyatyuvbvcqqerqqfrcqbvr" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>vdssqyduxvbrttydaccywrcrqarqcqxx</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="epyfpcvvrxeftcwfbqausyvqyufardax" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionXY.pypsub</PyP>
        <Uuid>cvdedyqdqrfetpsuarpeeqrytcfrptfp</Uuid>
        <Name>FunctionXY</Name>
        <Enabled>True</Enabled>
        <ID>cutfqrepxqaftayvbfcxrvwfyrqvswae</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x / 2 + y * y / 8 / x</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="svpyrffqtuvatvywbaqpfxyyytbsedvd" Name="Length" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="vdssqyduxvbrttydaccywrcrqarqcqxx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>taccptuqwvxutqedycbqfbdursbteqqq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cutfqrepxqaftayvbfcxrvwfyrqvswae" Name="Result" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="svpyrffqtuvatvywbaqpfxyyytbsedvd" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>edrsttwtfysetsraapudrbdwdtqvsbpd</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="taccptuqwvxutqedycbqfbdursbteqqq" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="cbbedecbtqpptracyfudypepewptfwsq" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>evwvrycaxbxutcecbwcedqqvyfdfupsf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(1009.65, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="Height">3048.0</DefaultValue>
            <DefaultValue Name="CenterPointZPosition">1072</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="cutfqrepxqaftayvbfcxrvwfyrqvswae" Name="Result" />
            </Constraint>
            <Constraint Name="CenterPoint.X">
                <Link NodeId="edrsttwtfysetsraapudrbdwdtqvsbpd" Name="Result" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeAngleInput.pypsub</PyP>
        <Uuid>a142ae78-2e3e-40a3-8864-d577cc97826c</Uuid>
        <Name>&gt;cut rotation</Name>
        <Enabled>True</Enabled>
        <ID>veadxcetsdcbtfctydyqbqwsysaecrpb</ID>
        <DefaultValues>
            <DefaultValue Name="Angle" Text="Cut rotation" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>ersdccucybuxtssfyttfuwrreprcdbtc</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ReferencePoint">
                <Link NodeId="evwvrycaxbxutcecbwcedqqvyfdfupsf" Name="CenterPoint" />
            </Constraint>
            <Constraint Name="XAngle">
                <Link NodeId="veadxcetsdcbtfctydyqbqwsysaecrpb" Name="Angle" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="evwvrycaxbxutcecbwcedqqvyfdfupsf" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>fcurreybewawtswdyefcafcaffdrwrqv</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="fuuyvyqcvrdstsbbadqpstcdafwyctsy" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="ersdccucybuxtssfyttfuwrreprcdbtc" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>eqvbsaqeetvbtxyyywcdrfbsrfdctfux</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(304.8, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="cbbedecbtqpptracyfudypepewptfwsq" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeCutBRepWithPlane.pypsub</PyP>
        <Uuid>edsaryxfbqsfteceyuydydyeydaxvprd</Uuid>
        <Name>CutBRepWithPlane</Name>
        <Enabled>True</Enabled>
        <ID>adpbdddarrxettfxxssycvupsvyprbwq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="BRep">
                <Link NodeId="eqvbsaqeetvbtxyyywcdrfbsrfdctfux" Name="Cylinder" />
            </Constraint>
            <Constraint Name="Plane">
                <Link NodeId="qepbrawvbwwatyfaywcaayvdwcfqfdvd" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>rvcdytyrtfxftpsdypexbareesefpqyr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ToPoint">Point3D(0.0, 457.2, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="adpbdddarrxettfxxssycvupsvyprbwq" Name="BRepAbove" />
            </Constraint>
            <Constraint Name="ToPoint.Y">
                <Link NodeId="sswfeaewstxetvwqypawfxtqarpdsyyr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>cqwwpwvvxbaqttexaurfxdcsyxepcvew</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointZPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="cbbedecbtqpptracyfudypepewptfwsq" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="ecdyrtfywqtytqeuxpwuqpdudbdvqvax" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="ceyrufvwtxcwtbaaybwaraaesdtstted" Name="Length" />
            </Constraint>
            <Constraint Name="PlacementPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>vqcwfwqrceautdwraypsddqrsbrcxvxx</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(0.0, 457.2, 0.0)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="adpbdddarrxettfxxssycvupsvyprbwq" Name="BRepBelow" />
            </Constraint>
            <Constraint Name="FromPoint.Y">
                <Link NodeId="sswfeaewstxetvwqypawfxtqarpdsyyr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>sfxccwsddpyrttytbxyxxqurqwcxasdt</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="rvcdytyrtfxftpsdypexbareesefpqyr" Name="Objects" />
                <Link NodeId="cqwwpwvvxbaqttexaurfxdcsyxepcvew" Name="Box" />
                <Link NodeId="vqcwfwqrceautdwraypsddqrsbrcxvxx" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>xuwdqrfudbrptqaybarccerfcavruabu</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uecfcruuubyatyuvbvcqqerqqfrcqbvr" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="sfxccwsddpyrttytbxyxxqurqwcxasdt" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="eqvbsaqeetvbtxyyywcdrfbsrfdctfux" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>cuxaabqcyccxtdetbcsddbyrwsvdqwtf</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="pvxxyucwrbyctbtdxaycewdfdsvqfbfw" Name="OutputObject" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="fcurreybewawtswdyefcafcaffdrwrqv" Name="OutputObject" />
                <Link NodeId="xuwdqrfudbrptqaybarccerfcavruabu" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>drbaxwdatyyttpesyecfddeqqyuwtbav</ID>
        <DefaultValues>
            <DefaultValue Name="ReferencePoint" Visible="false" />
            <DefaultValue Name="ReferencePoint.X" Visible="false" />
            <DefaultValue Name="ReferencePoint.Y" Visible="false" />
            <DefaultValue Name="ReferencePoint.Z" Visible="false" />
            <DefaultValue Name="RepeatCount" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="XAngle">
                <Link NodeId="saxfwerbrarbtvdeatsfbtrwxfeppvry" Name="Value" />
            </Constraint>
            <Constraint Name="YAngle">
                <Link NodeId="saxfwerbrarbtvdeatsfbtrwxfeppvry" Name="Value" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="cuxaabqcyccxtdetbcsddbyrwsvdqwtf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;include pipe</Name>
        <Enabled>True</Enabled>
        <ID>prdtqxreupestberaarpurtxddrdvstv</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Include pipe">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>vrxurduccpdttwytyufyeyudxpvaexyt</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="prdtqxreupestberaarpurtxddrdvstv" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="drbaxwdatyyttpesyecfddeqqyuwtbav" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>aaduaadfquaxtdwrapqrsctvwfafbauc</ID>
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
                <Link NodeId="vrxurduccpdttwytyufyeyudxpvaexyt" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;include boot</Name>
        <Enabled>True</Enabled>
        <ID>byasxcervwqftdutyvuteabufyxbpctr</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Include boot">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>tfsasqyxyfuvtwpqbqrqxxyayvvtbcqp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value2">25.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="cedsqbqddayytvxwxxrpybtssawsuwdx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;boot diameter</Name>
        <Enabled>True</Enabled>
        <ID>abpspqwuvaacteyqbspuvdfbevyvtura</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Diameter">1397.0</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Min">
                <Link NodeId="tfsasqyxyfuvtwpqbqrqxxyayvvtbcqp" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;boot thickness</Name>
        <Enabled>True</Enabled>
        <ID>vcauwpsxydpdttxwxsuabybavdwrdwqv</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Thickness">152.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>uxudqvsreyartcuxxqpwtvrqqxercqdb</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="abpspqwuvaacteyqbspuvdfbevyvtura" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>yxpeytauecuptbyxasbqqeutyrdrvrcq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(304.8, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="uxudqvsreyartcuxxqpwtvrqqxercqdb" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="vcauwpsxydpdttxwxsuabybavdwrdwqv" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeCutBRepWithPlane.pypsub</PyP>
        <Uuid>edsaryxfbqsfteceyuydydyeydaxvprd</Uuid>
        <Name>CutBRepWithPlane</Name>
        <Enabled>True</Enabled>
        <ID>evdttfuswetxtvtybevsdxtfrxaafeqs</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="BRep">
                <Link NodeId="yxpeytauecuptbyxasbqqeutyrdrvrcq" Name="Cylinder" />
            </Constraint>
            <Constraint Name="Plane">
                <Link NodeId="qepbrawvbwwatyfaywcaayvdwcfqfdvd" Name="Plane" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>ebdqfcbbyyxstwupbeceuycsrfbqbbru</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ToPoint">Point3D(0.0, 457.2, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="evdttfuswetxtvtybevsdxtfrxaafeqs" Name="BRepAbove" />
            </Constraint>
            <Constraint Name="ToPoint.Y">
                <Link NodeId="sswfeaewstxetvwqypawfxtqarpdsyyr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>uxxerdwrquuatesxxceutcbxsututccf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, 0.0, 304.8)</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointZPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="vcauwpsxydpdttxwxsuabybavdwrdwqv" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="ecdyrtfywqtytqeuxpwuqpdudbdvqvax" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="abpspqwuvaacteyqbspuvdfbevyvtura" Name="Length" />
            </Constraint>
            <Constraint Name="PlacementPoint.Z">
                <Link NodeId="ycdstupwquxptrdtauqyweubfdutxqrs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>asvwedcfwvsxtpvpyaspepdwrffrqcae</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(0.0, 457.2, 0.0)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="evdttfuswetxtvtybevsdxtfrxaafeqs" Name="BRepBelow" />
            </Constraint>
            <Constraint Name="FromPoint.Y">
                <Link NodeId="sswfeaewstxetvwqypawfxtqarpdsyyr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>vcfafddsscuetsdfyvytpuvyyddraqsc</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="ebdqfcbbyyxstwupbeceuycsrfbqbbru" Name="Objects" />
                <Link NodeId="uxxerdwrquuatesxxceutcbxsututccf" Name="Box" />
                <Link NodeId="asvwedcfwvsxtpvpyaspepdwrffrqcae" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>ruxtfcuadcvytqcexbdwecexsbtdywws</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uecfcruuubyatyuvbvcqqerqqfrcqbvr" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="vcfafddsscuetsdfyvytpuvyyddraqsc" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="yxpeytauecuptbyxasbqqeutyrdrvrcq" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>apuqprcxtefytxasbwuwdwadfeyapcxb</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="ruxtfcuadcvytqcexbdwecexsbtdywws" Name="OutputObject" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="pvxxyucwrbyctbtdxaycewdfdsvqfbfw" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>xxxepbyxpqqctxdaaadutawufbfrxasb</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="byasxcervwqftdutyvuteabufyxbpctr" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="apuqprcxtefytxasbwuwdwadfeyapcxb" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>sqaawqrwxeyqtdxcbetsrypscsveyder</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ZAngle">
                <Link NodeId="drbaxwdatyyttpesyecfddeqqyuwtbav" Name="ZAngle" />
            </Constraint>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="xxxepbyxpqqctxdaaadutawufbfrxasb" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>ceudwrwxpuectqevbcrxdbfwfxpbyqye</ID>
        <DefaultValues>
            <DefaultValue Name="Layer" Visible="false" />
            <DefaultValue Name="Pen" Visible="false" />
            <DefaultValue Name="PenByLayer" Visible="false" />
            <DefaultValue Name="Stroke" Visible="false" />
            <DefaultValue Name="StrokeByLayer" Visible="false" />
            <DefaultValue Name="Color" Text="Boot Color">16</DefaultValue>
            <DefaultValue Name="ColorByLayer" Visible="false" />
            <DefaultValue Name="UseHelpConstruction" Visible="false" />
            <DefaultValue Name="Surface" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="sqaawqrwxeyqtdxcbetsrypscsveyder" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>