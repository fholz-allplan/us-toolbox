<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1001" Text="Tab name">
            <Expander TextId="1003" Text="Plate">
                <Node ID="aaquwwxyrvsctpcbbawduactqudtqvuw" />
                <Node ID="qrctwurvvrwqtbxvbebwquupwpytabtc" />
                <Node ID="xpqqxyywwurftfbbxtyrutpefespwbaf" />
                <Node ID="rfyddbfbrepstuwfarptrtdrcyxcuyqq" />
                <Node ID="vpatusuxysebtfvbxswxcusyscapvfdw" />
                <Node ID="bbbffsbqbfyptaurbpcdbepebqxsbucx" />
            </Expander>
            <Expander TextId="1004" Text="Studs">
                <Node ID="brtsuawdaaaptwxsbauterfqycwqywcu" />
                <Node ID="depwyvqwfcvvtxryxpvqrdewtqaaerty" />
                <Node ID="stvwcrfevsqwtpbaxxeraypadteaqxpf" />
                <Node ID="vwerdtasavwbtrftxwvdvfapfvuwtbdw" />
                <Node ID="ssyuqbucwydstxeeyprbtcbtppdvubpu" />
                <Node ID="rbfpsrpbdqsctfdfyuecpfsxtxuuqsvt" />
                <Node ID="rxxvxaxctyrxtvtcaywfvufabraqywty" />
                <Node ID="esxqtvuatqxftrrfywusswefauvreydv" />
            </Expander>
            <Expander TextId="1016" Text="Rebar">
                <Node ID="sbxpqcexfyxutrefyecxsywwfybweuqe" />
                <Node ID="fcxddeeafvxxtffrbydrcbcsdscysbpx" />
                <Node ID="ycuwpyyfrreetrpqafsswfsvppypbwbr" />
                <Node ID="aqrvtupawxeetybpywvbcpctdddvvbdf" />
                <Node ID="tfbattwpxqcwtwtpxxqpfrrqepdxvqac" />
            </Expander>
            <Expander TextId="1020" Text="Settings">
                <Node ID="xwveubwtsbqctefsbertqesbauxucvxq" />
                <Node ID="wdrbecvbwcwytrvuxwrexbcrrdpstwdu" />
                <Node ID="wrxwywqwrbeutbfxbsuuvvbbvwayecbv" />
                <Node ID="tvqcxwupyfdstvytytbfvbvbbffauypw" />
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
        <SubElements>Plate with studs and bars.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;length</Name>
        <Enabled>True</Enabled>
        <ID>aaquwwxyrvsctpcbbawduactqudtqvuw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Length">304.8</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;width</Name>
        <Enabled>True</Enabled>
        <ID>qrctwurvvrwqtbxvbebwquupwpytabtc</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Width">152.4</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;thickness</Name>
        <Enabled>True</Enabled>
        <ID>xpqqxyywwurftfbbxtyrutpefespwbaf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Thickness">9.525</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;return for angle plate</Name>
        <Enabled>True</Enabled>
        <ID>rfyddbfbrepstuwfarptrtdrcyxcuyqq</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Return for angle plate" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;angle height</Name>
        <Enabled>True</Enabled>
        <ID>vpatusuxysebtfvbxswxcusyscapvfdw</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Angle height">152.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="rfyddbfbrepstuwfarptrtdrcyxcuyqq" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;include bars</Name>
        <Enabled>True</Enabled>
        <ID>sbxpqcexfyxutrefyecxsywwfybweuqe</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Include bars" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;bar count</Name>
        <Enabled>True</Enabled>
        <ID>aqrvtupawxeetybpywvbcpctdddvvbdf</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Count">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="sbxpqcexfyxutrefyecxsywwfybweuqe" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>bxsbrcxyqdxxtctyydbbrxrubfyxdacd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="aqrvtupawxeetybpywvbcpctdddvvbdf" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;bar spacing</Name>
        <Enabled>True</Enabled>
        <ID>tfbattwpxqcwtwtpxxqpfrrqepdxvqac</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Spacing">152.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="sbxpqcexfyxutrefyecxsywwfybweuqe" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>cxcuxycdartstypdbrbpavqtxrvtttqb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="bxsbrcxyqdxxtctyydbbrxrubfyxdacd" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="tfbattwpxqcwtwtpxxqpfrrqepdxvqac" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>dqfqfxrrxcsatwbbyuppryafxpsffvaf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="DivisionValue">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cxcuxycdartstypdbrbpavqtxrvtttqb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>strudewadrdwtuqqxbbuutctebxycttd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="dqfqfxrrxcsatwbbyuppryafxpsffvaf" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>xvusuaufrwawttqubbwfydeacvdffupb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="StartPoint">Point3D(-76.2, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="StartPoint.X" Visible="false" />
            <DefaultValue Name="EndPoint">Point3D(76.2, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="EndPoint.X" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint.X">
                <Link NodeId="strudewadrdwtuqqxbbuutctebxycttd" Name="Result" />
            </Constraint>
            <Constraint Name="EndPoint.X">
                <Link NodeId="dqfqfxrrxcsatwbbyuppryafxpsffvaf" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByCount.pypsub</PyP>
        <Uuid>tteqwcvutbcvtsrpxscyuyawceeubxur</Uuid>
        <Name>DivisionPointsByCount</Name>
        <Enabled>True</Enabled>
        <ID>yeqxussqvqpdtfyyavxcqdwvfewawqex</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentCount">
                <Link NodeId="bxsbrcxyqdxxtctyydbbrxrubfyxdacd" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="xvusuaufrwawttqubbwfydeacvdffupb" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;bar diameter</Name>
        <Enabled>True</Enabled>
        <ID>ycuwpyyfrreetrpqafsswfsvppypbwbr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Diameter">12.7</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="sbxpqcexfyxutrefyecxsywwfybweuqe" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>bteabusuawdutfeabsdxabvcsyqpeyxc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ycuwpyyfrreetrpqafsswfsvppypbwbr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeMassAddition.pypsub</PyP>
        <Uuid>vesppcyscbdytqbayqsywybspwtadwye</Uuid>
        <Name>MassAddition</Name>
        <Enabled>True</Enabled>
        <ID>etyutrrftutctrtpatrtpyupwdpsbbvd</ID>
        <Constraints>
            <Constraint Name="AdditionValues">
                <Link NodeId="bteabusuawdutfeabsdxabvcsyqpeyxc" Name="Result" />
                <Link NodeId="xpqqxyywwurftfbbxtyrutpefespwbaf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;bar length</Name>
        <Enabled>True</Enabled>
        <ID>fcxddeeafvxxtffrbydrcbcsdscysbpx</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Length">914.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="sbxpqcexfyxutrefyecxsywwfybweuqe" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>yctsyrxraewstswabfeadutfxfqwccxp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, -15.875, 15.875)</DefaultValue>
            <DefaultValue Name="CenterPoint.X" Visible="false" />
            <DefaultValue Name="CenterPoint.Y" Visible="false" />
            <DefaultValue Name="CenterPoint.Z" Visible="false" />
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="CenterPointZPosition" Visible="false" />
            <DefaultValue Name="TopOpen" Visible="false" />
            <DefaultValue Name="BottomOpen" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="bteabusuawdutfeabsdxabvcsyqpeyxc" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="fcxddeeafvxxtffrbydrcbcsdscysbpx" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="etyutrrftutctrtpatrtpyupwdpsbbvd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>pffwdpefreextpswyffptpecyvvpbcxw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ToPoint">
                <Link NodeId="yeqxussqvqpdtfyyavxcqdwvfewawqex" Name="Points" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="yctsyrxraewstswabfeadutfxfqwccxp" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>tepddvrxwqbwtuwtycdsrfwsttfyettw</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="sbxpqcexfyxutrefyecxsywwfybweuqe" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="pffwdpefreextpswyffptpecyvvpbcxw" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;include studs</Name>
        <Enabled>True</Enabled>
        <ID>brtsuawdaaaptwxsbauterfqycwqywcu</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Include studs">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;corner studs</Name>
        <Enabled>True</Enabled>
        <ID>esxqtvuatqxftrrfywusswefauvreydv</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Corner studs" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>ttppsdpwadtrtqxdysbcfavyfabpwxqd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="qrctwurvvrwqtbxvbebwquupwpytabtc" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>vxeeuqbawuxxtayvayrqvuaqqxsadctc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ttppsdpwadtrtqxdysbcfavyfabpwxqd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>ascfstvaeuwstpxbyswqeuwbcpqvxbff</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="vxeeuqbawuxxtayvayrqvuaqqxsadctc" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="xpqqxyywwurftfbbxtyrutpefespwbaf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;x count</Name>
        <Enabled>True</Enabled>
        <ID>vwerdtasavwbtrftxwvdvfapfvuwtbdw</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="X count">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="brtsuawdaaaptwxsbauterfqycwqywcu" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>ffecxptpsttctecfarqbfeuauyfcrcsw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x==1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="vwerdtasavwbtrftxwvdvfapfvuwtbdw" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;diamter</Name>
        <Enabled>True</Enabled>
        <ID>stvwcrfevsqwtpbaxxeraypadteaqxpf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Diameter">12.7</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="brtsuawdaaaptwxsbauterfqycwqywcu" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>qcvpbuduseaytuxyyrxexacapravtbvw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="stvwcrfevsqwtpbaxxeraypadteaqxpf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;stud length</Name>
        <Enabled>True</Enabled>
        <ID>depwyvqwfcvvtxryxpvqrdewtqaaerty</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Length">101.6</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>uqtqtsssxyrxttxbyawwcbctxaywaedp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 9.525)</DefaultValue>
            <DefaultValue Name="CenterPoint.X" Visible="false" />
            <DefaultValue Name="CenterPoint.Y" Visible="false" />
            <DefaultValue Name="CenterPoint.Z" Visible="false" />
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 0.0, 50.8)</DefaultValue>
            <DefaultValue Name="CenterPointZPosition" Visible="false" />
            <DefaultValue Name="TopOpen" Visible="false" />
            <DefaultValue Name="BottomOpen" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="qcvpbuduseaytuxyyrxexacapravtbvw" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="depwyvqwfcvvtxryxpvqrdewtqaaerty" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="xpqqxyywwurftfbbxtyrutpefespwbaf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>curfwdcwwscetdvvaasayuwrsetdscqp</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="uqtqtsssxyrxttxbyawwcbctxaywaedp" Name="CenterPoint.Z" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="uqtqtsssxyrxttxbyawwcbctxaywaedp" Name="Height" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>uvwyrxssfetctvseawcbttqccrusqtyq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value2">1.4</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="uqtqtsssxyrxttxbyawwcbctxaywaedp" Name="Radius" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>bpyssarpedcctrbsbptupfbavvbtbrfb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 111.125)</DefaultValue>
            <DefaultValue Name="CenterPoint.X" Visible="false" />
            <DefaultValue Name="CenterPoint.Y" Visible="false" />
            <DefaultValue Name="CenterPoint.Z" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="uvwyrxssfetctvseawcbttqccrusqtyq" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="uqtqtsssxyrxttxbyawwcbctxaywaedp" Name="Radius" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="curfwdcwwscetdvvaasayuwrsetdscqp" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>ueuasdybvsvrttyqxpqrqsxqdcerprpt</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="uqtqtsssxyrxttxbyawwcbctxaywaedp" Name="Cylinder" />
                <Link NodeId="bpyssarpedcctrbsbptupfbavvbtbrfb" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;minimum studs</Name>
        <Enabled>True</Enabled>
        <ID>usrqyfwapwssttteasbaxtdcpqvepycd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Value">2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>wctvqpbfbstptcbpxstcduqvuauuysfr</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="vwerdtasavwbtrftxwvdvfapfvuwtbdw" Name="Value" />
                <Link NodeId="usrqyfwapwssttteasbaxtdcpqvepycd" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>auxxrabcypspteadyqycfbpduatvxucb</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wctvqpbfbstptcbpxstcduqvuauuysfr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;x spacing</Name>
        <Enabled>True</Enabled>
        <ID>ssyuqbucwydstxeeyprbtcbtppdvubpu</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="X spacing">101.6</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="brtsuawdaaaptwxsbauterfqycwqywcu" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>ubxxxvfvddsuteycbcttqcqdrudsefwa</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="auxxrabcypspteadyqycfbpduatvxucb" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="ssyuqbucwydstxeeyprbtcbtppdvubpu" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>efptqaabveurtafqxxbxwbpeuutwbvcq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="DivisionValue">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ubxxxvfvddsuteycbcttqcqdrudsefwa" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>exabfaupwfxstuybypvbuwudevyuvdaw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="efptqaabveurtafqxxbxwbpeuutwbvcq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>ryvewsuucexytawuxessexqwpvcuatqv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="StartPoint">Point3D(-50.8, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="StartPoint.X" Visible="false" />
            <DefaultValue Name="EndPoint">Point3D(50.8, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="EndPoint.X" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint.X">
                <Link NodeId="exabfaupwfxstuybypvbuwudevyuvdaw" Name="Result" />
            </Constraint>
            <Constraint Name="EndPoint.X">
                <Link NodeId="efptqaabveurtafqxxbxwbpeuutwbvcq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByCount.pypsub</PyP>
        <Uuid>tteqwcvutbcvtsrpxscyuyawceeubxur</Uuid>
        <Name>DivisionPointsByCount</Name>
        <Enabled>True</Enabled>
        <ID>fffctxrtbstytqddxeuypqdrdaybaetw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentCount">
                <Link NodeId="auxxrabcypspteadyqycfbpduatvxucb" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="ryvewsuucexytawuxessexqwpvcuatqv" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>qcveaccyvctbtxwaypeqedvutsdeqqqw</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ToPoint">
                <Link NodeId="fffctxrtbstytqddxeuypqdrdaybaetw" Name="Points" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="ueuasdybvsvrttyqxpqrqsxqdcerprpt" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>qycedutwxtuftdqraqdesvyrfpawudtf</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="qcveaccyvctbtxwaypeqedvutsdeqqqw" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>efvdteswtyxatatxbwbxewdbxeadrxwv</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="ffecxptpsttctecfarqbfeuauyfcrcsw" Name="Result" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="ueuasdybvsvrttyqxpqrqsxqdcerprpt" Name="Object" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="qycedutwxtuftdqraqdesvyrfpawudtf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByVector.pypsub</PyP>
        <Uuid>qqfxubdwuyvwttaqyuuybdbwtawddxpd</Uuid>
        <Name>MoveByVector</Name>
        <Enabled>True</Enabled>
        <ID>csxcqvyetsuxtcxpxwfttqssdapaevsf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Distance">Vector3D(0.0, -66.675, 0.0)</DefaultValue>
            <DefaultValue Name="Distance.Y" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="efvdteswtyxatatxbwbxewdbxeadrxwv" Name="OutputObject" />
            </Constraint>
            <Constraint Name="Distance.Y">
                <Link NodeId="ascfstvaeuwstpxbyswqeuwbcpqvxbff" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>scffqvvdbwfstvaybruycafqpeppbraf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ReferencePoint">Point3D(0.0, -66.675, 9.525)</DefaultValue>
            <DefaultValue Name="ReferencePoint.Y" Visible="false" />
            <DefaultValue Name="ReferencePoint.Z" Visible="false" />
            <DefaultValue Name="XAngle">-45.0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="csxcqvyetsuxtcxpxwfttqssdapaevsf" Name="Objects" />
            </Constraint>
            <Constraint Name="ReferencePoint.Y">
                <Link NodeId="ascfstvaeuwstpxbyswqeuwbcpqvxbff" Name="Result" />
            </Constraint>
            <Constraint Name="ReferencePoint.Z">
                <Link NodeId="ascfstvaeuwstpxbyswqeuwbcpqvxbff" Name="Value2" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;y count</Name>
        <Enabled>True</Enabled>
        <ID>rbfpsrpbdqsctfdfyuecpfsxtxuuqsvt</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Y count">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="brtsuawdaaaptwxsbauterfqycwqywcu" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>uayefaxurvyvtutpypvesecespuaytwt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x==1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="rbfpsrpbdqsctfdfyuecpfsxtxuuqsvt" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeMaximum.pypsub</PyP>
        <Uuid>yqvxfwwdtvyatvsfxxqaasdwsupvxcfw</Uuid>
        <Name>Maximum</Name>
        <Enabled>True</Enabled>
        <ID>tercewwbxxcftrsfyvuqtdqtfuxffxqd</ID>
        <Constraints>
            <Constraint Name="Values">
                <Link NodeId="usrqyfwapwssttteasbaxtdcpqvepycd" Name="Value" />
                <Link NodeId="rbfpsrpbdqsctfdfyuecpfsxtxuuqsvt" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDecrement.pypsub</PyP>
        <Uuid>wwcqsdbabbuxtctfarrtctcpsrdfepyu</Uuid>
        <Name>OperatorDecrement</Name>
        <Enabled>True</Enabled>
        <ID>verartqayxxftrdebaacbysfbtcesruc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tercewwbxxcftrsfyvuqtdqtfuxffxqd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;y spacing</Name>
        <Enabled>True</Enabled>
        <ID>rxxvxaxctyrxtvtcaywfvufabraqywty</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Y spacing">50.8</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="brtsuawdaaaptwxsbauterfqycwqywcu" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>uspseddfdsbvtcurbvqvuauctpqpqsrf</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="verartqayxxftrdebaacbysfbtcesruc" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="rxxvxaxctyrxtvtcaywfvufabraqywty" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>wuxdbpwvsbttteyqypbqsessaapcyuce</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="DivisionValue">2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="uspseddfdsbvtcurbvqvuauctpqpqsrf" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorNegative.pypsub</PyP>
        <Uuid>udruqyedbbaetpfsapcccdwqauvptwbs</Uuid>
        <Name>OperatorNegative</Name>
        <Enabled>True</Enabled>
        <ID>vbfdryxuybcptfarayppsdtpeytybysy</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wuxdbpwvsbttteyqypbqsessaapcyuce" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>tbfseeywsburtevqaatxqdrybawcxsva</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="StartPoint">Point3D(0.0, -25.4, 0.0)</DefaultValue>
            <DefaultValue Name="StartPoint.Y" Visible="false" />
            <DefaultValue Name="EndPoint">Point3D(0.0, 25.4, 0.0)</DefaultValue>
            <DefaultValue Name="EndPoint.Y" Visible="false" />
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint.Y">
                <Link NodeId="vbfdryxuybcptfarayppsdtpeytybysy" Name="Result" />
            </Constraint>
            <Constraint Name="EndPoint.Y">
                <Link NodeId="wuxdbpwvsbttteyqypbqsessaapcyuce" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeDivisionPointsByCount.pypsub</PyP>
        <Uuid>tteqwcvutbcvtsrpxscyuyawceeubxur</Uuid>
        <Name>DivisionPointsByCount</Name>
        <Enabled>True</Enabled>
        <ID>yupqbperxwcwtrxfbyybvyawfdaqcdat</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="SegmentCount">
                <Link NodeId="verartqayxxftrdebaacbysfbtcesruc" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="tbfseeywsburtevqaatxqdrybawcxsva" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>turfawrpsutctbcayfddxqearsyqdatt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="ToPoint">
                <Link NodeId="yupqbperxwcwtrxfbyybvyawfdaqcdat" Name="Points" />
            </Constraint>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="efvdteswtyxatatxbwbxewdbxeadrxwv" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>dddyvfsaauaptbpcycyaupxapfasyatv</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="uayefaxurvyvtutpypvesecespuaytwt" Name="Result" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="efvdteswtyxatatxbwbxewdbxeadrxwv" Name="OutputObject" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="turfawrpsutctbcayfddxqearsyqdatt" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>atpacxacepcvtfsbyexdfvxtxdddewew</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="esxqtvuatqxftrrfywusswefauvreydv" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="scffqvvdbwfstvaybruycafqpeppbraf" Name="Objects" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="dddyvfsaauaptbpcycyaupxapfasyatv" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>aqvdsxbasptptyefyfdbucfudyraxdfp</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="brtsuawdaaaptwxsbauterfqycwqywcu" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="atpacxacepcvtfsbyexdfvxtxdddewew" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>rtrbryebvdcbtpeyavbbardpstrycyep</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint">Point3D(0.0, -76.2, 0.0)</DefaultValue>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="aaquwwxyrvsctpcbbawduactqudtqvuw" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="xpqqxyywwurftfbbxtyrutpefespwbaf" Name="Length" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="vpatusuxysebtfvbxswxcusyscapvfdw" Name="Length" />
            </Constraint>
            <Constraint Name="PlacementPoint.Y">
                <Link NodeId="vxeeuqbawuxxtayvayrqvuaqqxsadctc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>wfaqvfaxfvrdtwpraevdqbdtqaevfqtd</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="rfyddbfbrepstuwfarptrtdrcyxcuyqq" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="rtrbryebvdcbtpeyavbbardpstrycyep" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>tysdeeyeeacdtwwrxbucpbyevudcyfrf</ID>
        <DefaultValues>
            <DefaultValue Name="PlacementPoint" Visible="false" />
            <DefaultValue Name="PlacementPoint.X" Visible="false" />
            <DefaultValue Name="PlacementPoint.Y" Visible="false" />
            <DefaultValue Name="PlacementPoint.Z" Visible="false" />
            <DefaultValue Name="PlacementPointXPosition" Visible="false">1013</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition" Visible="false">1013</DefaultValue>
            <DefaultValue Name="PlacementPointZPosition" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="aaquwwxyrvsctpcbbawduactqudtqvuw" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="qrctwurvvrwqtbxvbebwquupwpytabtc" Name="Length" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="xpqqxyywwurftfbbxtyrutpefespwbaf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>rtpyuwbqycuetdtcacbsbdrctucbbtxb</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="tepddvrxwqbwtuwtycdsrfwsttfyettw" Name="OutputObject" />
                <Link NodeId="aqvdsxbasptptyefyfdbucfudyraxdfp" Name="OutputObject" />
                <Link NodeId="wfaqvfaxfvrdtwpraevdqbdtqaevfqtd" Name="OutputObject" />
                <Link NodeId="tysdeeyeeacdtwwrxbucpbyevudcyfrf" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>bbbffsbqbfyptaurbpcdbepebqxsbucx</ID>
        <DefaultValues>
            <DefaultValue Name="ReferencePoint" Visible="false" />
            <DefaultValue Name="ReferencePoint.X" Visible="false" />
            <DefaultValue Name="ReferencePoint.Y" Visible="false" />
            <DefaultValue Name="ReferencePoint.Z" Visible="false" />
            <DefaultValue Name="YAngle">180.0</DefaultValue>
            <DefaultValue Name="ZAngle">90.0</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="rtpyuwbqycuetdtcacbsbdrctucbbtxb" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;show plate name</Name>
        <Enabled>True</Enabled>
        <ID>xwveubwtsbqctefsbertqesbauxucvxq</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Show plate name" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;create as fixture</Name>
        <Enabled>True</Enabled>
        <ID>wdrbecvbwcwytrvuxwrexbcrrdpstwdu</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Create as fixture" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>swqryrccqqwvtctpaxffqrduveadescq</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="vwerdtasavwbtrftxwvdvfapfvuwtbdw" Name="Value" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="rbfpsrpbdqsctfdfyuecpfsxtxuuqsvt" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>qccvwxbttpaxtddtxdpdqduexeuxxpqp</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="esxqtvuatqxftrrfywusswefauvreydv" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="swqryrccqqwvtctpaxffqrduveadescq" Name="Value1" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="swqryrccqqwvtctpaxffqrduveadescq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>dbcrytauqyvrtdtwyydexpvtbbebatvr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">from math import floor
from fractions import Fraction

def function_to_execute(thickness, length, width, bolt_diameter, bolt_length, angle, angle_length, bolt_count):
    thickness /= 25.4
    length /= 25.4
    width /= 25.4
    bolt_diameter /= 25.4
    bolt_length /= 25.4
    angle_length /= 25.4
    
    angle_string = ''
    if angle:
        angle_string = ' x ' + feet_and_inches(angle_length) 

    return 'PL ' + feet_and_inches(thickness) + angle_string + " x " + feet_and_inches(width) + " x " + feet_and_inches(length) + " W/(" + str(bolt_count) + ") " + feet_and_inches(bolt_diameter) + "Ø x " + feet_and_inches(bolt_length) + " STUDS"

def convert(n):
    denominator = 8
    feet, r = int(floor(n) / 12), n % 12
    inches  = int(floor(r))
    numer   = int(round(denominator * (r - inches)))
    if numer == denominator:
        inches += 1
        numer = 0
     
    return feet, inches, Fraction(numer, denominator)
 
def show_inches(inches, fractions):
     
    if inches and fractions:
        return str(inches) + ' ' + str(fractions) + chr(34)
    elif inches or fractions: 
        return str(inches or fractions) + chr(34)
    else: return ''
 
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
        return ft + (ft and i and ' ') + i</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="xpqqxyywwurftfbbxtyrutpefespwbaf" Name="Length" />
                <Link NodeId="aaquwwxyrvsctpcbbawduactqudtqvuw" Name="Length" />
                <Link NodeId="qrctwurvvrwqtbxvbebwquupwpytabtc" Name="Length" />
                <Link NodeId="stvwcrfevsqwtpbaxxeraypadteaqxpf" Name="Length" />
                <Link NodeId="depwyvqwfcvvtxryxpvqrdewtqaaerty" Name="Length" />
                <Link NodeId="rfyddbfbrepstuwfarptrtdrcyxcuyqq" Name="Checkbox" />
                <Link NodeId="vpatusuxysebtfvbxswxcusyscapvfdw" Name="Length" />
                <Link NodeId="qccvwxbttpaxtddtxdpdqduexeuxxpqp" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Palettes\Layout\NodeTextProperty.pypsub</PyP>
        <Uuid>68809AAE-4CAA-4380-9E0D-0B40DB872C5C</Uuid>
        <Name>TextProperty</Name>
        <Enabled>True</Enabled>
        <ID>vypvabrpupcytyarbepeacydeppbdewt</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>eurqtfqfstdftrwcyusxxetruqdbeatp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="RefPoint">Point3D(914.4, 914.4, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="dbcrytauqyvrtdtwyydexpvtbbebatvr" Name="Result" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="vypvabrpupcytyarbepeacydeppbdewt" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\UserObjects\Fixture\NodeFixtureSlide.pypsub</PyP>
        <Uuid>9CE680AD-8D83-438D-892C-84811F14A01C</Uuid>
        <Name>FixtureSlide</Name>
        <Enabled>True</Enabled>
        <ID>ssqbwbtwuvastteaxdyrudtsvqvpepey</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="View">e3D_VIEW</DefaultValue>
            <DefaultValue Name="VisibilityGeo2D">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="SlideObjects">
                <Link NodeId="bbbffsbqbfyptaurbpcdbepebqxsbucx" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\UserObjects\Fixture\NodeFixture.pypsub</PyP>
        <Uuid>5245362C-C57B-45F4-82B4-8A3B15BFEB38</Uuid>
        <Name>Fixture</Name>
        <Enabled>True</Enabled>
        <ID>wrxwywqwrbeutbfxbsuuvvbbvwayecbv</ID>
        <DefaultValues>
            <DefaultValue Name="PointFixtureCatalogRef">Plates</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Name">
                <Link NodeId="eurqtfqfstdftrwcyusxxetruqdbeatp" Name="Text" />
            </Constraint>
            <Constraint Name="Slides">
                <Link NodeId="ssqbwbtwuvastteaxdyrudtsvqvpepey" Name="FixtureSlide" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>tvqcxwupyfdstvytytbfvbvbbffauypw</ID>
        <DefaultValues>
            <DefaultValue Name="Layer" Visible="false">0</DefaultValue>
            <DefaultValue Name="Pen" Visible="false">1</DefaultValue>
            <DefaultValue Name="PenByLayer" Visible="false" />
            <DefaultValue Name="Stroke" Visible="false">1</DefaultValue>
            <DefaultValue Name="StrokeByLayer" Visible="false" />
            <DefaultValue Name="Color">16</DefaultValue>
            <DefaultValue Name="ColorByLayer" Visible="false" />
            <DefaultValue Name="UseHelpConstruction" Visible="false" />
            <DefaultValue Name="Surface" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="bbbffsbqbfyptaurbpcdbepebqxsbucx" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>vbdexeuqaeeatvctyccwtrwcbpbucqsy</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="xwveubwtsbqctefsbertqesbauxucvxq" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="eurqtfqfstdftrwcyusxxetruqdbeatp" Name="TextElement" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorNot.pypsub</PyP>
        <Uuid>02226CAE-72BC-49C8-8D84-C13F5ED57970</Uuid>
        <Name>OperatorNot</Name>
        <Enabled>True</Enabled>
        <ID>rycptcxdprsqtwpwyufdbrxwbytpppxc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wdrbecvbwcwytrvuxwrexbcrrdpstwdu" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\UserObjects\Fixture\NodeFixturePlacement.pypsub</PyP>
        <Uuid>C626E2E8-B94C-4A1E-A69F-614AFFB26610</Uuid>
        <Name>FixturePlacement</Name>
        <Enabled>True</Enabled>
        <ID>tfeurafuddsptfsvxuvqvpvcqyxvdpdt</ID>
        <Constraints>
            <Constraint Name="PlanText">
                <Link NodeId="eurqtfqfstdftrwcyusxxetruqdbeatp" Name="Text" />
            </Constraint>
            <Constraint Name="Fixture">
                <Link NodeId="wrxwywqwrbeutbfxbsuuvvbbvwayecbv" Name="Fixture" />
            </Constraint>
            <Constraint Name="Attributes">
                <Link NodeId="wrxwywqwrbeutbfxbsuuvvbbvwayecbv" Name="Attributes" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>tcuvqaxybvertaxpycwbrdddwdabbqce</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="rycptcxdprsqtwpwyufdbrxwbytpppxc" Name="Value" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="tfeurafuddsptfsvxuvqvpvcqyxvdpdt" Name="FixturePlacement" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>cwxvudwbtcrdtewebstqfuvbbvsacufq</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="rycptcxdprsqtwpwyufdbrxwbytpppxc" Name="NotValue" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="tvqcxwupyfdstvytytbfvbvbbffauypw" Name="Elements" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>