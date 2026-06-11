<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="2" Text="Tab name">
            <Expander TextId="8" Text="Main adjustment">
                <Node ID="rstvurwabefctypsxdstyqvbsaubvqty" />
                <Node ID="qqcqryrstwwytxyybxxxvwdyaqbrtaaw" />
            </Expander>
            <Expander TextId="9" Text="Counter-balance adjustments selection">
                <Node ID="bfutvewyxpxvtqudbtsxbdfwpyrrsveq" />
            </Expander>
            <Expander TextId="14" Text="Filter">
                <Node ID="qxbdewyvybywtxaqbvqsdrqcfqrsepbv" />
                <Node ID="cxfuuasbfwattfxsavxfvucqcxtesypd" />
            </Expander>
            <Expander TextId="10" Text="Confirm locations before executing">
                <Node ID="xuesaysvtqfwtyxryvqqwevtysvsbbuc" />
            </Expander>
        </Tab>
        <Tab TextId="17" Text="Intro">
            <Expander TextId="16" Text="Intro">
                <Node ID="yexeqwbdxbxptecuywyduvewpadpsrtr" />
                <Node ID="qddqruwqrtpvtetxxererwwcsbaeratu" />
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
        <SubElements>Lifter adjustment.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Usr\Local\VisualScripts\NodeTutorialButtonUSR.pypsub</PyP>
        <Uuid>0daf7def-db25-4862-a687-64fe1f4b162a</Uuid>
        <Name>TutorialButtonUSR</Name>
        <Enabled>True</Enabled>
        <ID>yexeqwbdxbxptecuywyduvewpadpsrtr</ID>
        <DefaultValues>
            <DefaultValue Name="TutorialLink">Library\US Toolbox\Fixture Placement\Lifter placement and adjustment.mp4</DefaultValue>
            <DefaultValue Name="Tutorial" Text="Watch tutorial video" />
            <DefaultValue Name="InfoPicture" Visible="false" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>qddqruwqrtpvtetxxererwwcsbaeratu</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Continue" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="yexeqwbdxbxptecuywyduvewpadpsrtr" Name="TutorialLink" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPop.pypsub</PyP>
        <Uuid>rrusepauusfcteasywfvuxdqaewaxcyd</Uuid>
        <Name>ListPop</Name>
        <Enabled>True</Enabled>
        <ID>cyqvrvqrbdcxtdwybqwwrfqxywfaftrb</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="qddqruwqrtpvtetxxererwwcsbaeratu" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByAreaInput.pypsub</PyP>
        <Uuid>ddpvextxcuyptyvvxapaavcyrvtatdbu</Uuid>
        <Name>&gt;lifter to move</Name>
        <Enabled>True</Enabled>
        <ID>rstvurwabefctypsxdstyqvbsaubvqty</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Select lifter to move" />
            <DefaultValue Name="Reset" Text="Select lifter" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectFilter">
                <Link NodeId="cyqvrvqrbdcxtdwybqwwrfqxywfaftrb" Name="PopList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\PointsInput\NodePoint3DInput.pypsub</PyP>
        <Uuid>eewfedsqceqxtbxwxwtdeseaeaurbuyb</Uuid>
        <Name>&gt;new lifter location</Name>
        <Enabled>True</Enabled>
        <ID>qqcqryrstwwytxyybxxxvwdyaqbrtaaw</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="New lifter location" />
            <DefaultValue Name="Reset" Text="New location" />
            <DefaultValue Name="Point" Text="Select point">Point3D(3351.5347270551, 1766.6741065218, 0.0)</DefaultValue>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\CurvesInput\NodePolyline3DInput.pypsub</PyP>
        <Uuid>asquwfqrcxurtxpvbwxpcrxbcppewbee</Uuid>
        <Name>&gt;counter balance</Name>
        <Enabled>True</Enabled>
        <ID>bfutvewyxpxvtqudbtsxbdfwpyrrsveq</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Draw line over lifters to counter-balance adjustment" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;include smart symbols</Name>
        <Enabled>True</Enabled>
        <ID>qxbdewyvybywtxaqbvqsdrqcfqrsepbv</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="SmartSymbol">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;include fixtures</Name>
        <Enabled>True</Enabled>
        <ID>cxfuuasbfwattfxsavxfvucqcxtesypd</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Fixtures">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByPolyline.pypsub</PyP>
        <Uuid>urydwxeebxyutrysyuasyafbuxfprtrs</Uuid>
        <Name>SelectObjectsByPolyline</Name>
        <Enabled>True</Enabled>
        <ID>qcxsdvdeqqsctasqxcqxcsqduwbxxcff</ID>
        <Constraints>
            <Constraint Name="Polyline">
                <Link NodeId="bfutvewyxpxvtqudbtsxbdfwpyrrsveq" Name="Polyline" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>tqvravdayywptvtaxucxpvcwetxrfxde</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanIFW_ElementAdapter

def function_to_execute(objects, incl_smart_symbols, incl_fixtures):
    element_list = AllplanIFW_ElementAdapter.BaseElementAdapterList()
    objects = objects if isinstance(objects, list) else [objects]
    for object in objects:
    
        element_name = object.GetDisplayName()
        if incl_smart_symbols and element_name == "Instance of smart symbol":
            element_list.append(object)   
        if incl_fixtures and element_name == "Symbol fixture":
            element_list.append(object)   

    return element_list</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="qcxsdvdeqqsctasqxcqxcsqduwbxxcff" Name="SelectedObjects" />
                <Link NodeId="qxbdewyvybywtxaqbvqsdrqcfqrsepbv" Name="Checkbox" />
                <Link NodeId="cxfuuasbfwattfxsavxfvucqcxtesypd" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>cvcwtayvdebqtfrxbssfppxrvutfvqus</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="tqvravdayywptvtaxucxpvcwetxrfxde" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter">
                <Link NodeId="rstvurwabefctypsxdstyqvbsaubvqty" Name="SelectedObjects" />
                <Link NodeId="qxbdewyvybywtxaqbvqsdrqcfqrsepbv" Name="Checkbox" />
                <Link NodeId="cxfuuasbfwattfxsavxfvucqcxtesypd" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>fypcxcvcvpubtaffbvsdfrbvdwusbfyr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as ElementAdapter

def function_to_execute(item, list0):    # add the parameter here
    list1 = []
    list1.append(item)
    list0 = list0 if isinstance(list0, list) else [list0]
    for element_adapter in list0:
        list1.append(element_adapter)

    return list1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="cvcwtayvdebqtfrxbssfppxrvutfvqus" Name="Result" />
                <Link NodeId="tqvravdayywptvtaxucxpvcwetxrfxde" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\ObjectAccess\NodeGetObjectGeometry.pypsub</PyP>
        <Uuid>sybpxdpqsaeetexqyvseepvrafspaqsy</Uuid>
        <Name>GetObjectGeometry</Name>
        <Enabled>True</Enabled>
        <ID>ueeqevrsbatcttxeaawrsabddppbpfxv</ID>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="cvcwtayvdebqtfrxbssfppxrvutfvqus" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeBoundingBoxCenterPoints.pypsub</PyP>
        <Uuid>dbxcvsdqesudtcexxppqxbxbeysepaxw</Uuid>
        <Name>BoundingBoxCenterPoints</Name>
        <Enabled>True</Enabled>
        <ID>pybwaeessrqetyfxacfucyqpwyvxbfra</ID>
        <Constraints>
            <Constraint Name="BoundingBoxObject" ListState="1">
                <Link NodeId="ueeqevrsbatcttxeaawrsabddppbpfxv" Name="Geometry" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3DDeconstruct.pypsub</PyP>
        <Uuid>rqwfxusyfuaptvbcyyaqprvsqbffyaue</Uuid>
        <Name>Point3DDeconstruct</Name>
        <Enabled>True</Enabled>
        <ID>qtawbecfvbyftfypaudbuqxsvvtxresf</ID>
        <Constraints>
            <Constraint Name="Point">
                <Link NodeId="pybwaeessrqetyfxacfucyqpwyvxbfra" Name="CenterPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>seevawuqavbftfxuarqyactxtvuxrqpb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="qtawbecfvbyftfypaudbuqxsvvtxresf" Name="X" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="qtawbecfvbyftfypaudbuqxsvvtxresf" Name="Y" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>ftcbrsddrrwptxxbaqvcrtubrcuatxvw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="seevawuqavbftfxuarqyactxtvuxrqpb" Name="Point" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="qqcqryrstwwytxyybxxxvwdyaqbrtaaw" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>vyyqatysevaatbcsxbxesapavaucvscy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="ftcbrsddrrwptxxbaqvcrtubrcuatxvw" Name="EndPoint" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="ftcbrsddrrwptxxbaqvcrtubrcuatxvw" Name="StartPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3DDeconstruct.pypsub</PyP>
        <Uuid>rqwfxusyfuaptvbcyyaqprvsqbffyaue</Uuid>
        <Name>Point3DDeconstruct</Name>
        <Enabled>True</Enabled>
        <ID>yuqefxpbprettdcbbqwwqxrqqebtdbfs</ID>
        <Constraints>
            <Constraint Name="Point">
                <Link NodeId="vyyqatysevaatbcsxbxesapavaucvscy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>yfyqvqcycrpbtqeuabatefeuxepvudxw</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="tqvravdayywptvtaxucxpvcwetxrfxde" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>cbeqeevyweartpbtbvpttqtcxwuetued</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yuqefxpbprettdcbbqwwqxrqqebtdbfs" Name="X" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="yfyqvqcycrpbtqeuabatefeuxepvudxw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>dfvdrxvysarytqqqaeparcrybdrcbvqy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yuqefxpbprettdcbbqwwqxrqqebtdbfs" Name="Y" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="yfyqvqcycrpbtqeuabatefeuxepvudxw" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\ObjectAccess\NodeGetObjectGeometry.pypsub</PyP>
        <Uuid>sybpxdpqsaeetexqyvseepvrafspaqsy</Uuid>
        <Name>GetObjectGeometry</Name>
        <Enabled>True</Enabled>
        <ID>yddadvfqfceatsryxtfucdufvxdexwqd</ID>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="tqvravdayywptvtaxucxpvcwetxrfxde" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeBoundingBoxCenterPoints.pypsub</PyP>
        <Uuid>dbxcvsdqesudtcexxppqxbxbeysepaxw</Uuid>
        <Name>BoundingBoxCenterPoints</Name>
        <Enabled>True</Enabled>
        <ID>fvcfqepqsxwftxyxbesqcdqdbrwffwvt</ID>
        <Constraints>
            <Constraint Name="BoundingBoxObject" ListState="3">
                <Link NodeId="yddadvfqfceatsryxtfucdufvxdexwqd" Name="Geometry" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3DDeconstruct.pypsub</PyP>
        <Uuid>rqwfxusyfuaptvbcyyaqprvsqbffyaue</Uuid>
        <Name>Point3DDeconstruct</Name>
        <Enabled>True</Enabled>
        <ID>pewxursrbfdvtuwfxtsdrsrdbxtcybwt</ID>
        <Constraints>
            <Constraint Name="Point">
                <Link NodeId="fvcfqepqsxwftxyxbesqcdqdbrwffwvt" Name="CenterPoint" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>dcsavppsvpubtcewyebsfrbxrdpcrevy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="pewxursrbfdvtuwfxtsdrsrdbxtcybwt" Name="X" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="pewxursrbfdvtuwfxtsdrsrdbxtcybwt" Name="Y" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>frdrtpubrtfptvuvyfvwucusxeypvafa</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(-28.3515079862, 289.8394768951, 0.0)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="dcsavppsvpubtcewyebsfrbxrdpcrevy" Name="Point" />
            </Constraint>
            <Constraint Name="FromPoint.X">
                <Link NodeId="cbeqeevyweartpbtbvpttqtcxwuetued" Name="Result" />
            </Constraint>
            <Constraint Name="FromPoint.Y">
                <Link NodeId="dfvdrxvysarytqqqaeparcrybdrcbvqy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeLine3D.pypsub</PyP>
        <Uuid>ttfpcxddcceytqctywywycpxevapeapb</Uuid>
        <Name>Line3D</Name>
        <Enabled>True</Enabled>
        <ID>dbpctbaeeeeetwcsbfeubrxbbayyrcfa</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StartPoint">
                <Link NodeId="frdrtpubrtfptvuvyfvwucusxeypvafa" Name="ObjectsToMove" />
            </Constraint>
            <Constraint Name="EndPoint">
                <Link NodeId="frdrtpubrtfptvuvyfvwucusxeypvafa" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>accfcxwpwbbbtevabxvxqpqprrxsvyas</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="ftcbrsddrrwptxxbaqvcrtubrcuatxvw" Name="Line" />
                <Link NodeId="dbpctbaeeeeetwcsbfeubrxbbayyrcfa" Name="Line" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Usr\Local\VisualScripts\NodeGetViewWorldProjection.pypsub</PyP>
        <Uuid>a79dbb3db80345de849e31aca7f3b0e5</Uuid>
        <Name>GetViewWorldProjection</Name>
        <Enabled>True</Enabled>
        <ID>pussfabyxftqtqtdxvdtuquqyebtauay</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>xuesaysvtqfwtyxryvqqwevtysvsbbuc</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Execute" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="fypcxcvcvpubtaffbvsdfrbvdwusbfyr" Name="Result" />
                <Link NodeId="accfcxwpwbbbtevabxvxqpqprrxsvyas" Name="MergedList" />
                <Link NodeId="pussfabyxftqtqtdxvdtuquqyebtauay" Name="ViewWorldProjection" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>etwdsqruubbptfrcbaeawqeudwvtfapy</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_BasisElements as AllplanBasisElements
import NemAll_Python_Geometry as AllplanGeo
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_IFW_Input as AllplanIFW
from DocumentManager import DocumentManager

def function_to_execute(object, line, wvp):
    print("$$$$$$$$$$$$$$$$")
    print("$$$$$$$$$$$$$$$$")
    document_manager = DocumentManager.get_instance()
    doc = document_manager.document
    
    single_base_element_adapter_list = AllplanElementAdapter.BaseElementAdapterList()
    single_base_element_adapter_list.append(object)
    
    
    undo = AllplanIFW.UndoRedoService(doc)
    
    rotation_point = AllplanGeo.Point2D(line.GetCenterPoint().X, line.GetCenterPoint().Y)
    AllplanBaseElements.RotateElements(doc, single_base_element_adapter_list, rotation_point, 180., wvp)
    
    rotation_point = AllplanGeo.Point2D(line.GetEndPoint().X, line.GetEndPoint().Y)
    AllplanBaseElements.RotateElements(doc, single_base_element_adapter_list, rotation_point, 180., wvp)
    
    undo.CollectElementsForMultipleTransactions()
    undo.CreateUndoStep()
     
    
    # element = AllplanBaseElements.GetElement(object)
    # element_props = element.GetMacroPlacementProperties()
    # vector = Geometry.Vector3D(line.StartPoint, line.EndPoint)
    # matrix = element_props.Matrix
    # print(element_props)
    # print(element_props.Matrix)
    # matrix.Translate(vector)
    # element_props.Matrix = matrix
    # print(element_props.Matrix)
    # element.SetMacroPlacementProperties(element_props)
    # print(element.GetMacroPlacementProperties())
    
    
    # AllplanBaseElements.ModifyElements([element])
    
    # # print(line.EndPoint)
    
    
    # matrix = Geometry.Matrix3D()
    # matrix.SetTranslation(Geometry.Vector3D(line.StartPoint, line.EndPoint))
    
    
    # transformed_elements = AllplanBaseElements.ElementTransform(vector, 0, 0, 0, [element])
    # print(transformed_elements)
    
    
    # transformed_elements = AllplanBaseElements.ElementTransform(matrix,[object])
    # AllplanBaseElements.ModifyElements(transformed_elements)
    # lib_element = AllplanBaseElements.LibraryElement(base_element_adapter)
    # doc = self.coord_input.GetInputViewDocument()
    # single_base_element_adapter_list = AllplanElementAdapter.BaseElementAdapterList()
    # single_base_element_adapter_list.append(object)
    

    
    # print(object)
    # success, matrix = AllplanBaseElements.PythonPartService.GetPlacementMatrix(object)
    
    # new_point = line.EndPoint - line.StartPoint
    # library_element = AllplanBasisElements.GetElement(object)
    # print(new_point)
    
    
    # print(matrix)
    # vector = Geometry.Vector3D(line.StartPoint, line.EndPoint)
    # print("%%%%%%%%%%%%%%")
    # print(vector)
    # matrix.Translate(vector)
    # print("%%%%%%%%%%%%%%")
    # print(matrix)
    
    # AllplanBaseElements.PythonPartService.GetPlacementMatrix(object)
    
    
    # # undo = AllplanIFW.UndoRedoService(doc)   
    # objects = [object]
    # # transformed_elements = BaseElements.ElementTransform(matrix, objects)
    # # BaseElements.ModifyElements(transformed_elements)
    # # undo.CollectElementsForMultipleTransactions()
    # undo.CreateUndoStep()
    
    print("$$$$$$$$$$$$$$$$")
    return rotation_point</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="xuesaysvtqfwtyxryvqqwevtysvsbbuc" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeRestartScript.pypsub</PyP>
        <Uuid>vctycsppvctxtwyuabxwufwvydqxytws</Uuid>
        <Name>RestartScript</Name>
        <Enabled>True</Enabled>
        <ID>safabqtdrqvwtwtdyeruvdcqpwyqafbw</ID>
        <Constraints>
            <Constraint Name="NodeConnector">
                <Link NodeId="etwdsqruubbptfrcbaeawqeudwvtfapy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>